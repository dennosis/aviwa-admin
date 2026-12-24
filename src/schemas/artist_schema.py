from typing import Optional
from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_string
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtistBase(BaseModel):
    name: str
    description: str
    creative_process: Optional[str]
    address: Optional[str]

    @field_validator("name", "description", mode="before")
    @classmethod
    def validate_text_fields(cls, value, info):
        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )

    @field_validator("creative_process", "address", mode="before")
    @classmethod
    def validate_optional_text_fields(cls, value, info):
        if value is None:
            return None

        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )


class ArtistCreate(ArtistBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtistUpdate(ArtistBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtistResponse(ArtistBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
