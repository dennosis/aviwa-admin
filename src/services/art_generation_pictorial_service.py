from services.base_crud_service import BaseCrudService
from schemas.art_generation_pictorial_schema import (
    ArtGenerationPictorialCreate,
    ArtGenerationPictorialUpdate,
)
from models.art_generation_pictorial_model import ArtGenerationPictorial


class ArtGenerationPictorialService(
    BaseCrudService[
        ArtGenerationPictorial,
        ArtGenerationPictorialCreate,
        ArtGenerationPictorialUpdate,
    ]
):
    pass
