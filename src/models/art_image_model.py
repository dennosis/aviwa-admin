from sqlalchemy import Column, SmallInteger, ForeignKey, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtImage(Base, AuditMixin):
    __tablename__ = TableName.ART_IMAGE

    art_id = Column(
        ColumnName.ART_ID,
        Integer,
        ForeignKey(f"{TableName.ART}.{CtrColumnName.ID}"),
        nullable=False,
    )
    storage_id = Column(
        ColumnName.STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )
    order = Column(ColumnName.ORDER, SmallInteger, nullable=False)
