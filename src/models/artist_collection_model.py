from sqlalchemy import Column, String, Text
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName


class ArtistCollection(Base, AuditMixin):
    __tablename__ = TableName.ARTIST_COLLECTION

    name = Column(ColumnName.NAME, String(255), nullable=False)
    description = Column(ColumnName.DESCRIPTION, Text, nullable=True)
