from typing import Union, get_args, get_origin
from pydantic import BaseModel, model_validator
from sqlalchemy.sql import and_, true
from sqlalchemy.sql.elements import ColumnElement
from sqlalchemy.orm import InstrumentedAttribute

ALLOWED_TYPES = {int, str}


class FilterParams(BaseModel):
    @model_validator(mode="before")
    @classmethod
    def validate_field_types(cls, data):
        for field_name, field_info in cls.model_fields.items():
            annotation = field_info.annotation
            origin = get_origin(annotation)

            # permite: int, str
            if annotation in ALLOWED_TYPES:
                continue

            # permite: list[int], list[str]
            if origin is list:
                args = get_args(annotation)
                if args and args[0] in ALLOWED_TYPES:
                    continue

            # permite: int | None, str | None, list[int] | None, list[str] | None
            if origin is Union:
                inner = [
                    a for a in get_args(annotation) if not isinstance(a, type(None))
                ]
                if len(inner) == 1:
                    inner_type = inner[0]
                    inner_origin = get_origin(inner_type)
                    if inner_type in ALLOWED_TYPES:
                        continue
                    if inner_origin is list:
                        args = get_args(inner_type)
                        if args and args[0] in ALLOWED_TYPES:
                            continue

            raise TypeError(
                f"Field '{field_name}' has unsupported type '{annotation}'. "
                f"Only int, str, list[int], list[str] (and their Optional variants) are allowed."
            )

        return data


def build_in_filters(
    params: FilterParams,
    model: type,
    custom_builders: dict[str, callable] = None,
) -> ColumnElement:
    conditions: list[ColumnElement] = []

    if custom_builders:
        valid_keys = set(params.__class__.model_fields.keys())
        invalid = set(custom_builders.keys()) - valid_keys
        if invalid:
            raise ValueError(f"custom_builders keys inválidas: {invalid}")

    for field, value in params.model_dump(exclude_none=True).items():

        if not value and value != 0:
            continue

        if field in (custom_builders or {}):
            conditions.append(custom_builders[field](value))

        else:
            column = getattr(model, field, None)

            if column is None:
                continue

            if isinstance(value, list):
                conditions.append(column.in_(value))
            else:
                conditions.append(column == value)

    return and_(*conditions)


def build_fragment_filter(field: InstrumentedAttribute[str], fragments: list[str]):
    if not fragments:
        return true()

    def escape(s: str) -> str:
        return s.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")

    return and_(
        *(field.ilike(f"%{escape(fragment)}%", escape="\\") for fragment in fragments)
    )
