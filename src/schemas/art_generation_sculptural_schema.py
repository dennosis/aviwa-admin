from pydantic import BaseModel
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtGenerationSculpturalBase(BaseModel):
    art_video_storage_id: int


class ArtGenerationSculpturalCreate(
    ArtGenerationSculpturalBase, UserAuditSchema, SnakeInputModel
):
    pass


class ArtGenerationSculpturalUpdate(
    ArtGenerationSculpturalBase, UserAuditSchema, SnakeInputModel
):
    pass


class ArtGenerationSculpturalResponse(
    ArtGenerationSculpturalBase, IdSchema, AuditSchema, CamelOutputModel
):
    pass
