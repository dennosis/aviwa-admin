from controllers.base_crud_controller import BaseCrudController
from schemas.artist_tag_schema import (
    ArtistTagCreate,
    ArtistTagUpdate,
    ArtistTagResponse,
)
from models.artist_tag_model import ArtistTag


class ArtistTagController(
    BaseCrudController[
        ArtistTag,
        ArtistTagCreate,
        ArtistTagUpdate,
        ArtistTagResponse,
    ]
):
    response_schema = ArtistTagResponse
