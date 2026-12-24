from services.base_crud_service import BaseCrudService
from schemas.artist_image_schema import (
    ArtistImageCreate,
    ArtistImageUpdate,
)
from models.artist_image_model import ArtistImage


class ArtistImageService(
    BaseCrudService[ArtistImage, ArtistImageCreate, ArtistImageUpdate]
):
    pass
