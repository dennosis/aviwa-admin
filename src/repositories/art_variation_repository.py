from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_variation_schema import (
    ArtVariationCreate,
    ArtVariationUpdate,
)
from models.art_variation_model import ArtVariation


class ArtVariationRepository(
    BaseCrudRepository[ArtVariation, ArtVariationCreate, ArtVariationUpdate]
):
    model = ArtVariation
