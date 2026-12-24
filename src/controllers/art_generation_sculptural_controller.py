from controllers.base_crud_controller import BaseCrudController
from schemas.art_generation_sculptural_schema import (
    ArtGenerationSculpturalCreate,
    ArtGenerationSculpturalUpdate,
    ArtGenerationSculpturalResponse,
)
from models.art_generation_sculptural_model import ArtGenerationSculptural


class ArtGenerationSculpturalController(
    BaseCrudController[
        ArtGenerationSculptural,
        ArtGenerationSculpturalCreate,
        ArtGenerationSculpturalUpdate,
        ArtGenerationSculpturalResponse,
    ]
):
    response_schema = ArtGenerationSculpturalResponse
