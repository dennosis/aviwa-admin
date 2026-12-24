from controllers.base_crud_controller import BaseCrudController
from schemas.art_tag_schema import (
    ArtTagCreate,
    ArtTagUpdate,
    ArtTagResponse,
)
from models.art_tag_model import ArtTag


class ArtTagController(
    BaseCrudController[
        ArtTag,
        ArtTagCreate,
        ArtTagUpdate,
        ArtTagResponse,
    ]
):
    response_schema = ArtTagResponse
