from controllers.base_crud_controller import BaseCrudController
from schemas.artist_schema import (
    ArtistCreate,
    ArtistUpdate,
    ArtistResponse,
)
from models.artist_model import Artist


class ArtistController(
    BaseCrudController[
        Artist,
        ArtistCreate,
        ArtistUpdate,
        ArtistResponse,
    ]
):
    response_schema = ArtistResponse
