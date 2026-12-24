from typing import Generic, Optional, Type
from services.base_read_service import BaseReadService
from repositories.base_crud_repository import BaseCrudRepository
from core.types import ModelT, CreateSchemaT, UpdateSchemaT
from core.exceptions import NotFoundError

# TODO: substituir o valor fixo pelo código do usuário autenticado
DEFAULT_AUDIT_USER = "system"


class BaseCrudService(
    BaseReadService[ModelT],
    Generic[ModelT, CreateSchemaT, UpdateSchemaT],
):
    repo: BaseCrudRepository[ModelT, CreateSchemaT, UpdateSchemaT]

    def __init__(
        self,
        repo: Type[BaseCrudRepository[ModelT, CreateSchemaT, UpdateSchemaT]],
    ):
        super().__init__(repo)

    def create(self, data: CreateSchemaT) -> ModelT:
        # TODO: alterar para o usuário autenticado
        data.created_by = DEFAULT_AUDIT_USER
        data.updated_by = DEFAULT_AUDIT_USER
        return self.repo.create(data)

    def update(self, item_id: int, data: UpdateSchemaT) -> Optional[ModelT]:
        # TODO: alterar para o usuário autenticado
        data.updated_by = DEFAULT_AUDIT_USER
        item = self.repo.update(item_id, data)
        if item is None:
            raise NotFoundError(f"Registro não encontrado: {item_id}.")
        return item

    def delete(self, item_id: int) -> Optional[ModelT]:
        item = self.repo.delete(item_id)
        if item is None:
            raise NotFoundError(f"Registro não encontrado: {item_id}.")
        return item
