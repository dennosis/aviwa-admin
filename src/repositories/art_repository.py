from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_schema import ArtCreate, ArtUpdate
from models.art_model import Art


class ArtRepository(BaseCrudRepository[Art, ArtCreate, ArtUpdate]):
    model = Art
