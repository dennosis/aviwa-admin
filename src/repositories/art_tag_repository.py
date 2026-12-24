from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_tag_schema import ArtTagCreate, ArtTagUpdate
from models.art_tag_model import ArtTag


class ArtTagRepository(BaseCrudRepository[ArtTag, ArtTagCreate, ArtTagUpdate]):
    model = ArtTag
