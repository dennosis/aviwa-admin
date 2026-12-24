from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_string, validate_positive_number
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtTagItemBase(BaseModel):
    name: str
    description: str
    art_tag_category_id: int
    order: int

    @field_validator("name", "description", mode="before")
    @classmethod
    def validate_text_fields(cls, value, info):
        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )

    @field_validator("order")
    @classmethod
    def validate_numbers(cls, value: int, info):
        return validate_positive_number(
            value,
            field_name=info.field_name,
        )


class ArtTagItemCreate(ArtTagItemBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtTagItemUpdate(ArtTagItemBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtTagItemResponse(ArtTagItemBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
