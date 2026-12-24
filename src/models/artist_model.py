from sqlalchemy import Column, String, Text
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName


class Artist(Base, AuditMixin):
    __tablename__ = TableName.ARTIST

    name = Column(ColumnName.NAME, String(255), nullable=False)
    description = Column(ColumnName.DESCRIPTION, Text, nullable=False)
    creative_process = Column(ColumnName.CREATIVE_PROCESS, Text, nullable=True)
    address = Column(ColumnName.ADDRESS, String(255), nullable=True)
