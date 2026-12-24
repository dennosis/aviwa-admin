from repositories.base_crud_repository import BaseCrudRepository
from schemas.artist_image_schema import (
    ArtistImageCreate,
    ArtistImageUpdate,
)
from models.artist_image_model import ArtistImage


class ArtistImageRepository(
    BaseCrudRepository[ArtistImage, ArtistImageCreate, ArtistImageUpdate]
):
    model = ArtistImage
