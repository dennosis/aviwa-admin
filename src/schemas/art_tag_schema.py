from pydantic import BaseModel
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtTagBase(BaseModel):
    art_id: int
    art_tag_item_id: int


class ArtTagCreate(ArtTagBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtTagUpdate(ArtTagBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtTagResponse(ArtTagBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
