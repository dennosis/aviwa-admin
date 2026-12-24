from services.base_crud_service import BaseCrudService
from schemas.art_generation_sculptural_schema import (
    ArtGenerationSculpturalCreate,
    ArtGenerationSculpturalUpdate,
)
from models.art_generation_sculptural_model import ArtGenerationSculptural


class ArtGenerationSculpturalService(
    BaseCrudService[
        ArtGenerationSculptural,
        ArtGenerationSculpturalCreate,
        ArtGenerationSculpturalUpdate,
    ]
):
    pass
