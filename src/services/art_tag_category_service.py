from services.base_crud_service import BaseCrudService
from schemas.art_tag_category_schema import (
    ArtTagCategoryCreate,
    ArtTagCategoryUpdate,
)
from models.art_tag_category_model import ArtTagCategory


class ArtTagCategoryService(
    BaseCrudService[ArtTagCategory, ArtTagCategoryCreate, ArtTagCategoryUpdate]
):
    pass
