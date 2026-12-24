from services.base_crud_service import BaseCrudService
from schemas.art_schema import (
    ArtCreate,
    ArtUpdate,
)
from models.art_model import Art


class ArtService(BaseCrudService[Art, ArtCreate, ArtUpdate]):
    pass
