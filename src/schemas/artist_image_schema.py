from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_positive_number
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtistImageBase(BaseModel):
    artist_id: int
    storage_id: int
    order: int

    @field_validator("order")
    @classmethod
    def validate_numbers(cls, value: int, info):
        return validate_positive_number(
            value,
            field_name=info.field_name,
        )


class ArtistImageCreate(ArtistImageBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtistImageUpdate(ArtistImageBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtistImageResponse(ArtistImageBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
