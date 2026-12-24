from typing import Generic, Optional, Type
from services.base_read_service import BaseReadService
from repositories.base_crud_repository import BaseCrudRepository
from auth.core.soe.models.soe_user import SoeUser
from core.types import ModelT, CreateSchemaT, UpdateSchemaT
from core.exceptions import NotFoundError


class BaseCrudService(
    BaseReadService[ModelT],
    Generic[ModelT, CreateSchemaT, UpdateSchemaT],
):
    repo: BaseCrudRepository[ModelT, CreateSchemaT, UpdateSchemaT]

    def __init__(
        self,
        user: SoeUser,
        repo: Type[BaseCrudRepository[ModelT, CreateSchemaT, UpdateSchemaT]],
    ):
        super().__init__(user, repo)

    def create(self, data: CreateSchemaT) -> ModelT:
        data.created_by = str(self.user.user_code)
        data.updated_by = str(self.user.user_code)
        return self.repo.create(data)

    def update(self, item_id: int, data: UpdateSchemaT) -> Optional[ModelT]:
        data.updated_by = str(self.user.user_code)
        item = self.repo.update(item_id, data)
        if item is None:
            raise NotFoundError(f"Registro não encontrado: {item_id}.")
        return item

    def delete(self, item_id: int) -> Optional[ModelT]:
        item = self.repo.delete(item_id)
        if item is None:
            raise NotFoundError(f"Registro não encontrado: {item_id}.")
        return item
