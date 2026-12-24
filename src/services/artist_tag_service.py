from services.base_crud_service import BaseCrudService
from schemas.artist_tag_schema import (
    ArtistTagCreate,
    ArtistTagUpdate,
)
from models.artist_tag_model import ArtistTag


class ArtistTagService(BaseCrudService[ArtistTag, ArtistTagCreate, ArtistTagUpdate]):
    pass
