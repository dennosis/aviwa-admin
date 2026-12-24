from controllers.base_crud_controller import BaseCrudController
from schemas.artist_collection_schema import (
    ArtistCollectionCreate,
    ArtistCollectionUpdate,
    ArtistCollectionResponse,
)
from models.artist_collection_model import ArtistCollection


class ArtistCollectionController(
    BaseCrudController[
        ArtistCollection,
        ArtistCollectionCreate,
        ArtistCollectionUpdate,
        ArtistCollectionResponse,
    ]
):
    response_schema = ArtistCollectionResponse
