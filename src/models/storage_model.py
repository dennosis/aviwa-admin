from sqlalchemy import Column, Integer, String
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName


class Storage(Base, AuditMixin):
    __tablename__ = TableName.STORAGE

    url = Column(ColumnName.URL, String(255), nullable=False)
    size = Column(ColumnName.SIZE, Integer, nullable=False)  # Tamanho em bytes
    mime_type = Column(ColumnName.MIME_TYPE, String(100), nullable=False)
    reference = Column(ColumnName.REFERENCE, String(255), nullable=True)
