from controllers.base_crud_controller import BaseCrudController
from schemas.art_schema import (
    ArtCreate,
    ArtUpdate,
    ArtResponse,
)
from models.art_model import Art


class ArtController(
    BaseCrudController[
        Art,
        ArtCreate,
        ArtUpdate,
        ArtResponse,
    ]
):
    response_schema = ArtResponse
