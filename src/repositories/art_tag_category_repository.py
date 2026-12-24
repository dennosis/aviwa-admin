from repositories.base_crud_repository import BaseCrudRepository
from schemas.art_tag_category_schema import (
    ArtTagCategoryCreate,
    ArtTagCategoryUpdate,
)
from models.art_tag_category_model import ArtTagCategory


class ArtTagCategoryRepository(
    BaseCrudRepository[ArtTagCategory, ArtTagCategoryCreate, ArtTagCategoryUpdate]
):
    model = ArtTagCategory
