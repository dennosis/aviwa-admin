from services.base_crud_service import BaseCrudService
from schemas.art_tag_schema import (
    ArtTagCreate,
    ArtTagUpdate,
)
from models.art_tag_model import ArtTag


class ArtTagService(BaseCrudService[ArtTag, ArtTagCreate, ArtTagUpdate]):
    pass
