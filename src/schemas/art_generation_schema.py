from pydantic import BaseModel
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtGenerationBase(BaseModel):
    art_storage_id: int
    generation_type: int


class ArtGenerationCreate(ArtGenerationBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtGenerationUpdate(ArtGenerationBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtGenerationResponse(ArtGenerationBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
