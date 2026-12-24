from controllers.base_crud_controller import BaseCrudController
from schemas.art_tag_item_schema import (
    ArtTagItemCreate,
    ArtTagItemUpdate,
    ArtTagItemResponse,
)
from models.art_tag_item_model import ArtTagItem


class ArtTagItemController(
    BaseCrudController[
        ArtTagItem,
        ArtTagItemCreate,
        ArtTagItemUpdate,
        ArtTagItemResponse,
    ]
):
    response_schema = ArtTagItemResponse
