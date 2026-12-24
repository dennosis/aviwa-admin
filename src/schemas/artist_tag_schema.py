from pydantic import BaseModel
from core.types import UserAuditSchema, CamelOutputModel, SnakeInputModel
from schemas.audit_schema import AuditSchema
from schemas.id_schema import IdSchema


# pylint: disable=duplicate-code
class ArtistTagBase(BaseModel):
    artist_id: int
    artist_tag_item_id: int


class ArtistTagCreate(ArtistTagBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtistTagUpdate(ArtistTagBase, UserAuditSchema, SnakeInputModel):
    pass


class ArtistTagResponse(ArtistTagBase, IdSchema, AuditSchema, CamelOutputModel):
    pass
