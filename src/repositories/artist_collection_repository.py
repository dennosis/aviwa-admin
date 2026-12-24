from repositories.base_crud_repository import BaseCrudRepository
from schemas.artist_collection_schema import (
    ArtistCollectionCreate,
    ArtistCollectionUpdate,
)
from models.artist_collection_model import ArtistCollection


class ArtistCollectionRepository(
    BaseCrudRepository[ArtistCollection, ArtistCollectionCreate, ArtistCollectionUpdate]
):
    model = ArtistCollection
