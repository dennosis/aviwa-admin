from sqlalchemy import Column, SmallInteger, ForeignKey, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtistImage(Base, AuditMixin):
    __tablename__ = TableName.ARTIST_IMAGE

    artist_id = Column(
        ColumnName.ARTIST_ID,
        Integer,
        ForeignKey(f"{TableName.ARTIST}.{CtrColumnName.ID}"),
        nullable=False,
    )
    storage_id = Column(
        ColumnName.STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )
    order = Column(ColumnName.ORDER, SmallInteger, nullable=False)
