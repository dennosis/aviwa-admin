from enum import Enum
from fastapi import status


class TableName(str, Enum):
    def __str__(self) -> str:
        return self.value

    ART = "art"
    ART_GENERATION = "art_generation"
    ART_GENERATION_PICTORIAL = "art_generation_pictorial"
    ART_GENERATION_SCULPTURAL = "art_generation_sculptural"
    ART_IMAGE = "art_image"
    ART_TAG = "art_tag"
    ART_TAG_CATEGORY = "art_tag_category"
    ART_TAG_ITEM = "art_tag_item"
    ART_VARIATION = "art_variation"
    ARTIST = "artist"
    ARTIST_COLLECTION = "artist_collection"
    ARTIST_IMAGE = "artist_image"
    ARTIST_TAG = "artist_tag"
    ARTIST_TAG_CATEGORY = "artist_tag_category"
    ARTIST_TAG_ITEM = "artist_tag_item"
    STORAGE = "storage"


class ColumnName(str, Enum):
    def __str__(self):
        return str(self.value)

    ADDRESS = "address"
    ART_GENERATION_ID = "art_generation_id"
    ART_ID = "art_id"
    ART_IMAGE_STORAGE_ID = "art_image_storage_id"
    ART_STORAGE_ID = "art_storage_id"
    ART_TAG_CATEGORY_ID = "art_tag_category_id"
    ART_TAG_ITEM_ID = "art_tag_item_id"
    ART_VIDEO_STORAGE_ID = "art_video_storage_id"
    ARTIST_COLLECTION_ID = "artist_collection_id"
    ARTIST_ID = "artist_id"
    ARTIST_TAG_CATEGORY_ID = "artist_tag_category_id"
    ARTIST_TAG_ITEM_ID = "artist_tag_item_id"
    CODE = "code"
    COLLECTION = "collection"
    CREATIVE_PROCESS = "creative_process"
    DEPTH = "depth"
    DESCRIPTION = "description"
    FRAME_PROFILE_PATH = "frame_profile_path"
    FRAME_TEXTURE_STORAGE_ID = "frame_texture_storage_id"
    GENERATION_TYPE = "generation_type"
    HEIGHT = "height"
    MANUFACTURING_TIME = "manufacturing_time"
    MAX_ITEMS = "max_items"
    MIME_TYPE = "mime_type"
    NAME = "name"
    ORDER = "order"
    PRICE = "price"
    QUANTITY_STOCK = "quantity_stock"
    REFERENCE = "reference"
    SIZE = "size"
    STORAGE_ID = "storage_id"
    URL = "url"
    WEIGHT = "weight"
    WIDTH = "width"
    YEAR = "year"


class CtrColumnName(str, Enum):
    def __str__(self):
        return str(self.value)

    ID = "id"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    CREATED_BY = "created_by"
    UPDATED_BY = "updated_by"


class ResponseMessages:
    DEFAULT = {
        status.HTTP_200_OK: "Sucesso",
        status.HTTP_400_BAD_REQUEST: "Erro de regra de negócio",
        status.HTTP_401_UNAUTHORIZED: "Credenciais de acesso não informadas ou inválidas",
        status.HTTP_403_FORBIDDEN: "Usuário não autorizado nesta operação",
        status.HTTP_404_NOT_FOUND: "Recurso não encontrado",
        status.HTTP_500_INTERNAL_SERVER_ERROR: "Erro inesperado no servidor",
    }


class LogCode(str, Enum):
    def __str__(self):
        return str(self.value)

    APPLICATION_RUNNING = "APPLICATION_RUNNING"
    APPLICATION_SHUTDOWN = "APPLICATION_SHUTDOWN"

    ERROR_AUTH = "ERROR_AUTH"


class GenerationType(int, Enum):
    PICTORIAL = 1
    SCULPTURAL = 2
