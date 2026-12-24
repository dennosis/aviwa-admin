from controllers.base_crud_controller import BaseCrudController
from schemas.artist_tag_item_schema import (
    ArtistTagItemCreate,
    ArtistTagItemUpdate,
    ArtistTagItemResponse,
)
from models.artist_tag_item_model import ArtistTagItem


class ArtistTagItemController(
    BaseCrudController[
        ArtistTagItem,
        ArtistTagItemCreate,
        ArtistTagItemUpdate,
        ArtistTagItemResponse,
    ]
):
    response_schema = ArtistTagItemResponse
