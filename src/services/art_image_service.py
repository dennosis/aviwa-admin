from services.base_crud_service import BaseCrudService
from schemas.art_image_schema import (
    ArtImageCreate,
    ArtImageUpdate,
)
from models.art_image_model import ArtImage


class ArtImageService(BaseCrudService[ArtImage, ArtImageCreate, ArtImageUpdate]):
    pass
