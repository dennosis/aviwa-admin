from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_generation_schema import (
    ArtGenerationCreate,
    ArtGenerationUpdate,
)
from models.art_generation_model import ArtGeneration


class ArtGenerationRepository(
    BaseCrudRepository[
        ArtGeneration,
        ArtGenerationCreate,
        ArtGenerationUpdate,
    ]
):
    model = ArtGeneration
