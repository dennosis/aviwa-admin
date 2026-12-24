from typing import Optional
from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_url, validate_string
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# TODO: verifica enums para
# pylint: disable=duplicate-code
class StorageBase(BaseModel):
    url: str
    size: int
    mime_type: str
    reference: Optional[str] = None

    @field_validator("url")
    @classmethod
    def validate_url(cls, value: str):
        return validate_url(
            value,
            field_name="url",
        )

    @field_validator("reference", mode="before")
    @classmethod
    def validate_optional_text_fields(cls, value, info):
        if value is None:
            return None

        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )


class StorageCreate(StorageBase, UserAuditSchema, SnakeInputModel):
    pass


class StorageUpdate(StorageBase, UserAuditSchema, SnakeInputModel):
    pass


class StorageResponse(StorageBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
