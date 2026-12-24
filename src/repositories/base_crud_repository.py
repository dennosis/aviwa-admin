"""
Repository com as funções bsicas para um crud
"""

from typing import Type, Generic, Optional, Dict
from sqlalchemy.exc import SQLAlchemyError
from core.types import ModelT, CreateSchemaT, UpdateSchemaT
from repositories.base_read_repository import BaseReadRepository


class BaseCrudRepository(
    BaseReadRepository[ModelT], Generic[ModelT, CreateSchemaT, UpdateSchemaT]
):

    model: Type[ModelT] = None

    def create(self, data: CreateSchemaT) -> ModelT:
        try:
            instance = self.model(**data.model_dump())
            self.db.add(instance)
            self.db.commit()
            self.db.refresh(instance)
            return instance
        except SQLAlchemyError as ex:
            self.db.rollback()
            raise ex

    def update(self, item_id: int, data: UpdateSchemaT) -> Optional[ModelT]:
        instance = self.get_by_id(item_id)
        if not instance:
            return None
        update_data: Dict = data.model_dump(
            exclude_unset=True, exclude={"id", "created_by"}
        )
        for key, value in update_data.items():
            setattr(instance, key, value)
        try:
            self.db.commit()
            self.db.refresh(instance)
            return instance
        except SQLAlchemyError as ex:
            self.db.rollback()
            raise ex

    def delete(self, item_id: int) -> Optional[ModelT]:
        instance = self.get_by_id(item_id)
        if not instance:
            return None

        try:
            self.db.delete(instance)
            self.db.commit()
            return instance
        except SQLAlchemyError as ex:
            self.db.rollback()
            raise ex
