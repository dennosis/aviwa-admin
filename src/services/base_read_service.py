from typing import Generic, List, Optional, Type
from repositories.base_read_repository import BaseReadRepository
from auth.core.soe.models.soe_user import SoeUser
from core.types import ModelT
from core.exceptions import NotFoundError


class BaseReadService(Generic[ModelT]):
    def __init__(
        self,
        user: SoeUser,
        repo: Type[BaseReadRepository[ModelT]],
    ):
        self.user = user
        self.repo = repo

    def list(self) -> List[ModelT]:
        return self.repo.list_all()

    def get(self, item_id: int) -> Optional[ModelT]:
        item = self.repo.get_by_id(item_id)
        if item is None:
            raise NotFoundError(f"Registro não encontrado: {item_id}.")
        return item
