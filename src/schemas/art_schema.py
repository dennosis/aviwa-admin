from typing import Optional
from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_string, validate_positive_number
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtBase(BaseModel):
    name: str
    description: str
    code: str
    year: int
    artist_id: int
    artist_collection_id: Optional[int]

    @field_validator("name", "description", mode="before")
    @classmethod
    def validate_text_fields(cls, value, info):
        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )

    @field_validator("year")
    @classmethod
    def validate_numbers(cls, value: int, info):
        return validate_positive_number(
            value,
            field_name=info.field_name,
        )


class ArtCreate(ArtBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtUpdate(ArtBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtResponse(ArtBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
