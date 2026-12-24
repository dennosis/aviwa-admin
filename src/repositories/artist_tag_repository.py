from repositories.base_crud_repository import BaseCrudRepository
from schemas.artist_tag_schema import ArtistTagCreate, ArtistTagUpdate
from models.artist_tag_model import ArtistTag


class ArtistTagRepository(
    BaseCrudRepository[ArtistTag, ArtistTagCreate, ArtistTagUpdate]
):
    model = ArtistTag
