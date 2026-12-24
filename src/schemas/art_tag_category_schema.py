from typing import Optional
from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_string, validate_positive_number
from core.exceptions import ValidationError
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtTagCategoryBase(BaseModel):
    name: str
    description: str
    max_items: Optional[int]
    order: int

    @field_validator("name", "description", mode="before")
    @classmethod
    def validate_text_fields(cls, value, info):
        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )

    @field_validator("order", "max_items")
    @classmethod
    def validate_numbers(cls, value: Optional[int], info):
        if value is None:
            return None

        return validate_positive_number(
            value,
            field_name=info.field_name,
        )


class ArtTagCategoryCreate(ArtTagCategoryBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtTagCategoryUpdate(ArtTagCategoryBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtTagCategoryResponse(
    ArtTagCategoryBase, IdSchema, AuditSchema, CamelOutputModel
):
    pass
