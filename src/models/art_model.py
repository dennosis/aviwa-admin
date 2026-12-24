from sqlalchemy import Column, String, SmallInteger, Text, Integer, ForeignKey
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class Art(Base, AuditMixin):
    __tablename__ = TableName.ART

    name = Column(ColumnName.NAME, String(255), nullable=False)
    description = Column(ColumnName.DESCRIPTION, Text, nullable=False)
    code = Column(ColumnName.CODE, String(255), unique=True, nullable=False)
    year = Column(ColumnName.YEAR, SmallInteger, nullable=False)

    artist_id = Column(
        ColumnName.ARTIST_ID,
        Integer,
        ForeignKey(f"{TableName.ARTIST}.{CtrColumnName.ID}"),
        nullable=False,
    )

    artist_collection_id = Column(
        ColumnName.ARTIST_COLLECTION_ID,
        Integer,
        ForeignKey(f"{TableName.ARTIST_COLLECTION}.{CtrColumnName.ID}"),
        nullable=True,
    )
