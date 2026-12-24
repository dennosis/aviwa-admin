from services.base_crud_service import BaseCrudService
from schemas.artist_collection_schema import (
    ArtistCollectionCreate,
    ArtistCollectionUpdate,
)
from models.artist_collection_model import ArtistCollection


class ArtistCollectionService(
    BaseCrudService[ArtistCollection, ArtistCollectionCreate, ArtistCollectionUpdate]
):
    pass
