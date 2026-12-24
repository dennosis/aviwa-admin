from repositories.base_crud_repository import BaseCrudRepository
from schemas.storage_schema import StorageCreate, StorageUpdate
from models.storage_model import Storage


class StorageRepository(BaseCrudRepository[Storage, StorageCreate, StorageUpdate]):
    model = Storage
