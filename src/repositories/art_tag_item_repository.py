from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_tag_item_schema import ArtTagItemCreate, ArtTagItemUpdate
from models.art_tag_item_model import ArtTagItem


class ArtTagItemRepository(
    BaseCrudRepository[ArtTagItem, ArtTagItemCreate, ArtTagItemUpdate]
):
    model = ArtTagItem
