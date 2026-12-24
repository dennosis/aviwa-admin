from services.base_crud_service import BaseCrudService
from schemas.artist_tag_category_schema import (
    ArtistTagCategoryCreate,
    ArtistTagCategoryUpdate,
)
from models.artist_tag_category_model import ArtistTagCategory


class ArtistTagCategoryService(
    BaseCrudService[ArtistTagCategory, ArtistTagCategoryCreate, ArtistTagCategoryUpdate]
):
    pass
