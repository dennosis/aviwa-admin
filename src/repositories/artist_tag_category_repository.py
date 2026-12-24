from repositories.base_crud_repository import BaseCrudRepository
from schemas.artist_tag_category_schema import (
    ArtistTagCategoryCreate,
    ArtistTagCategoryUpdate,
)
from models.artist_tag_category_model import ArtistTagCategory


class ArtistTagCategoryRepository(
    BaseCrudRepository[
        ArtistTagCategory, ArtistTagCategoryCreate, ArtistTagCategoryUpdate
    ]
):
    model = ArtistTagCategory
