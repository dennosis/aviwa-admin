from services.base_crud_service import BaseCrudService
from schemas.art_tag_item_schema import (
    ArtTagItemCreate,
    ArtTagItemUpdate,
)
from models.art_tag_item_model import ArtTagItem


class ArtTagItemService(
    BaseCrudService[ArtTagItem, ArtTagItemCreate, ArtTagItemUpdate]
):
    pass
