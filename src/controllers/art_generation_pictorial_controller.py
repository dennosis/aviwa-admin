from controllers.base_crud_controller import BaseCrudController
from schemas.art_generation_pictorial_schema import (
    ArtGenerationPictorialCreate,
    ArtGenerationPictorialUpdate,
    ArtGenerationPictorialResponse,
)
from models.art_generation_pictorial_model import ArtGenerationPictorial


class ArtGenerationPictorialController(
    BaseCrudController[
        ArtGenerationPictorial,
        ArtGenerationPictorialCreate,
        ArtGenerationPictorialUpdate,
        ArtGenerationPictorialResponse,
    ]
):
    response_schema = ArtGenerationPictorialResponse
