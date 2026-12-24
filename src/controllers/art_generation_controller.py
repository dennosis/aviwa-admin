from controllers.base_crud_controller import BaseCrudController
from schemas.art_generation_schema import (
    ArtGenerationCreate,
    ArtGenerationUpdate,
    ArtGenerationResponse,
)
from models.art_generation_model import ArtGeneration


class ArtGenerationController(
    BaseCrudController[
        ArtGeneration,
        ArtGenerationCreate,
        ArtGenerationUpdate,
        ArtGenerationResponse,
    ]
):
    response_schema = ArtGenerationResponse
