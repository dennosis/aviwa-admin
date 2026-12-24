from controllers.base_crud_controller import BaseCrudController
from schemas.artist_image_schema import (
    ArtistImageCreate,
    ArtistImageUpdate,
    ArtistImageResponse,
)
from models.artist_image_model import ArtistImage


class ArtistImageController(
    BaseCrudController[
        ArtistImage,
        ArtistImageCreate,
        ArtistImageUpdate,
        ArtistImageResponse,
    ]
):
    response_schema = ArtistImageResponse
