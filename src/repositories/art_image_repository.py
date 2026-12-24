from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_image_schema import (
    ArtImageCreate,
    ArtImageUpdate,
)
from models.art_image_model import ArtImage


class ArtImageRepository(BaseCrudRepository[ArtImage, ArtImageCreate, ArtImageUpdate]):
    model = ArtImage
