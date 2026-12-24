from repositories.base_crud_repository import BaseCrudRepository
from schemas.artist_schema import ArtistCreate, ArtistUpdate
from models.artist_model import Artist


class ArtistRepository(BaseCrudRepository[Artist, ArtistCreate, ArtistUpdate]):
    model = Artist
