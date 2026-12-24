from services.base_crud_service import BaseCrudService
from schemas.storage_schema import StorageCreate, StorageUpdate
from models.storage_model import Storage


class StorageService(BaseCrudService[Storage, StorageCreate, StorageUpdate]):
    pass
