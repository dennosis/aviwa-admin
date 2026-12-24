from services.base_crud_service import BaseCrudService
from schemas.artist_schema import (
    ArtistCreate,
    ArtistUpdate,
)
from models.artist_model import Artist


class ArtistService(BaseCrudService[Artist, ArtistCreate, ArtistUpdate]):
    pass
