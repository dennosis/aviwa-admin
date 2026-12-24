from services.base_crud_service import BaseCrudService
from schemas.artist_tag_item_schema import (
    ArtistTagItemCreate,
    ArtistTagItemUpdate,
)
from models.artist_tag_item_model import ArtistTagItem


class ArtistTagItemService(
    BaseCrudService[ArtistTagItem, ArtistTagItemCreate, ArtistTagItemUpdate]
):
    pass
