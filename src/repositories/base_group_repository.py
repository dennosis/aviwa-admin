"""
Repository para leitura
"""

from typing import Type, Generic, List, Optional, Dict
from sqlalchemy.sql.elements import ColumnElement
from core.types import ModelT
from repositories.base_read_repository import BaseReadRepository


class BaseGroupRepository(BaseReadRepository[ModelT], Generic[ModelT]):

    model: Type[ModelT] = None

    def list_grouped(
        self,
        group_by_columns: List[ColumnElement] = None,
        filters: Optional[ColumnElement[bool]] = None,
        aggregates: Optional[List[ColumnElement]] = None,
        order_by: Optional[List[ColumnElement]] = None,
    ) -> List[Dict]:

        if group_by_columns is None and aggregates is None:
            raise ValueError(
                "At least one of group_by_columns or aggregates must be provided."
            )

        selection = (group_by_columns or []) + (aggregates or [])

        query = self.db.query(*selection)

        if filters is not None:
            query = query.filter(filters)

        if group_by_columns is not None:
            query = query.group_by(*group_by_columns)

        if order_by is not None:
            query = query.order_by(*order_by)

        return [row._asdict() for row in query.all()]
