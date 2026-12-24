from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_generation_pictorial_schema import (
    ArtGenerationPictorialCreate,
    ArtGenerationPictorialUpdate,
)
from models.art_generation_pictorial_model import ArtGenerationPictorial


class ArtGenerationPictorialRepository(
    BaseCrudRepository[
        ArtGenerationPictorial,
        ArtGenerationPictorialCreate,
        ArtGenerationPictorialUpdate,
    ]
):
    model = ArtGenerationPictorial
