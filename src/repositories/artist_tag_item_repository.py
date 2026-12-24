from repositories.base_crud_repository import BaseCrudRepository
from schemas.artist_tag_item_schema import ArtistTagItemCreate, ArtistTagItemUpdate
from models.artist_tag_item_model import ArtistTagItem


class ArtistTagItemRepository(
    BaseCrudRepository[ArtistTagItem, ArtistTagItemCreate, ArtistTagItemUpdate]
):
    model = ArtistTagItem
