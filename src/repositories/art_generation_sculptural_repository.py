from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_generation_sculptural_schema import (
    ArtGenerationSculpturalCreate,
    ArtGenerationSculpturalUpdate,
)
from models.art_generation_sculptural_model import ArtGenerationSculptural


class ArtGenerationSculpturalRepository(
    BaseCrudRepository[
        ArtGenerationSculptural,
        ArtGenerationSculpturalCreate,
        ArtGenerationSculpturalUpdate,
    ]
):
    model = ArtGenerationSculptural
