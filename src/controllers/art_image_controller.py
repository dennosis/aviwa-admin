from controllers.base_crud_controller import BaseCrudController
from schemas.art_image_schema import (
    ArtImageCreate,
    ArtImageUpdate,
    ArtImageResponse,
)
from models.art_image_model import ArtImage


class ArtImageController(
    BaseCrudController[
        ArtImage,
        ArtImageCreate,
        ArtImageUpdate,
        ArtImageResponse,
    ]
):
    response_schema = ArtImageResponse
