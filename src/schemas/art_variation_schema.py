from typing import Union
from pydantic import BaseModel, field_validator
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from core.validators import validate_string, validate_positive_number
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


class ArtVariationBase(BaseModel):
    name: str
    width: float
    height: float
    depth: float
    weight: float
    price: float
    art_id: int
    art_storage_id: int
    art_generation_id: int
    manufacturing_time: int
    quantity_stock: int

    @field_validator("name", mode="before")
    @classmethod
    def validate_text_fields(cls, value, info):
        return validate_string(
            value,
            field_name=info.field_name,
            min_length=5,
        )

    @field_validator(
        "width",
        "height",
        "depth",
        "weight",
        "price",
        "art_id",
        "art_storage_id",
        "art_generation_id",
        "manufacturing_time",
        "quantity_stock",
    )
    @classmethod
    def validate_numbers(cls, value: Union[int, float], info):
        return validate_positive_number(
            value,
            field_name=info.field_name,
        )


class ArtVariationCreate(ArtVariationBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtVariationUpdate(ArtVariationBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtVariationResponse(ArtVariationBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
