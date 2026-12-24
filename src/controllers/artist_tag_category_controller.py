from controllers.base_crud_controller import BaseCrudController
from schemas.artist_tag_category_schema import (
    ArtistTagCategoryCreate,
    ArtistTagCategoryUpdate,
    ArtistTagCategoryResponse,
)
from models.artist_tag_category_model import ArtistTagCategory


class ArtistTagCategoryController(
    BaseCrudController[
        ArtistTagCategory,
        ArtistTagCategoryCreate,
        ArtistTagCategoryUpdate,
        ArtistTagCategoryResponse,
    ]
):
    response_schema = ArtistTagCategoryResponse
