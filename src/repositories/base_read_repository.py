"""
Repository para leitura
"""

from typing import Type, Generic, List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy.sql.elements import ColumnElement
from sqlalchemy import func
from core.types import ModelT


class BaseReadRepository(Generic[ModelT]):

    model: Type[ModelT] = None

    def __init__(self, db: Session, *, model: Optional[Type[ModelT]] = None):
        self.db = db
        self.model = model or getattr(self.__class__, "model", None)
        if self.model is None:
            raise TypeError(
                f"❌ A classe '{self.__class__.__name__}' deve definir os atributo 'model' "
                f"(por herança ou via __init__)."
            )

    def list_all(
        self,
        filters: Optional[ColumnElement[bool]] = None,
        limit: Optional[int] = None,
    ) -> List[ModelT]:
        query = self.db.query(self.model)
        if filters is not None:
            query = query.filter(filters)
        if limit is not None:
            query = query.limit(limit)

        return query.all()

    def get_by_id(self, item_id: int) -> Optional[ModelT]:
        query = self.db.query(self.model).filter(self.model.id == item_id)
        return query.first()

    def get_paginated(
        self,
        page: int = 1,
        page_size: int = 20,
        filters: Optional[ColumnElement[bool]] = None,
        order_by: Optional[ColumnElement] = None,
    ) -> Tuple[List[ModelT], int]:
        offset = (page - 1) * page_size

        count_query = self.db.query(func.count()).select_from(self.model)
        if filters is not None:
            count_query = count_query.filter(filters)
        total: int = count_query.scalar() or 0

        query = self.db.query(self.model)
        if filters is not None:
            query = query.filter(filters)
        if order_by is not None:
            query = query.order_by(order_by)

        query = query.offset(offset).limit(page_size)

        return query.all(), total
