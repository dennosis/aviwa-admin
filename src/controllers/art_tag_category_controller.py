from controllers.base_crud_controller import BaseCrudController
from schemas.art_tag_category_schema import (
    ArtTagCategoryCreate,
    ArtTagCategoryUpdate,
    ArtTagCategoryResponse,
)
from models.art_tag_category_model import ArtTagCategory


class ArtTagCategoryController(
    BaseCrudController[
        ArtTagCategory,
        ArtTagCategoryCreate,
        ArtTagCategoryUpdate,
        ArtTagCategoryResponse,
    ]
):
    response_schema = ArtTagCategoryResponse
