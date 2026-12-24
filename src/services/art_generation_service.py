from services.base_crud_service import BaseCrudService
from schemas.art_generation_schema import (
    ArtGenerationCreate,
    ArtGenerationUpdate,
)
from models.art_generation_model import ArtGeneration


class ArtGenerationService(
    BaseCrudService[
        ArtGeneration,
        ArtGenerationCreate,
        ArtGenerationUpdate,
    ]
):
    pass
