# NOTE: para gerar automaticamente as migrations deve-se importar os modelos no init.

from .base_model import Base
from .art_generation_model import ArtGeneration
from .art_image_model import ArtImage
from .art_model import Art
from .art_tag_category_model import ArtTagCategory
from .art_tag_item_model import ArtTagItem
from .art_tag_model import ArtTag
from .art_variation_model import ArtVariation
from .artist_collection_model import ArtistCollection
from .artist_image_model import ArtistImage
from .artist_model import Artist
from .artist_tag_category_model import ArtistTagCategory
from .artist_tag_item_model import ArtistTagItem
from .artist_tag_model import ArtistTag
from .storage_model import Storage

__all__ = [
    "Base",
    "ArtGeneration",
    "ArtImage",
    "Art",
    "ArtTagCategory",
    "ArtTagItem",
    "ArtTag",
    "ArtVariation",
    "ArtistCollection",
    "ArtistImage",
    "Artist",
    "ArtistTagCategory",
    "ArtistTagItem",
    "ArtistTag",
    "Storage",
]
