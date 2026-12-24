from sqlalchemy import Column, String, Text, SmallInteger
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName


class ArtistTagCategory(Base, AuditMixin):
    __tablename__ = TableName.ARTIST_TAG_CATEGORY

    name = Column(ColumnName.NAME, String(255), nullable=False)
    description = Column(ColumnName.DESCRIPTION, Text, nullable=False)
    max_items = Column(ColumnName.MAX_ITEMS, SmallInteger, nullable=True)
    order = Column(ColumnName.ORDER, SmallInteger, nullable=False)
