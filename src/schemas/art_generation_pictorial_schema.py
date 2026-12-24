from typing import Any, Dict
from pydantic import BaseModel
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# TODO: verificar o frame_profile_path
# pylint: disable=duplicate-code
class ArtGenerationPictorialBase(BaseModel):
    width: float
    height: float
    depth: float
    art_video_storage_id: int
    frame_texture_storage_id: int
    frame_profile_path = Dict[str, Any]


class ArtGenerationPictorialCreate(
    ArtGenerationPictorialBase, UserAuditSchema, SnakeInputModel
):
    pass


class ArtGenerationPictorialUpdate(
    ArtGenerationPictorialBase, UserAuditSchema, SnakeInputModel
):
    pass


class ArtGenerationPictorialResponse(
    ArtGenerationPictorialBase, IdSchema, AuditSchema, CamelOutputModel
):
    pass
