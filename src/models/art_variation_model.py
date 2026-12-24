from sqlalchemy import Column, String, SmallInteger, ForeignKey, Numeric, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtVariation(Base, AuditMixin):
    __tablename__ = TableName.ART_VARIATION

    name = Column(ColumnName.NAME, String(255), nullable=False)
    width = Column(ColumnName.WIDTH, Numeric(8, 2), nullable=False)
    height = Column(ColumnName.HEIGHT, Numeric(8, 2), nullable=False)
    depth = Column(ColumnName.DEPTH, Numeric(8, 2), nullable=False)
    weight = Column(ColumnName.WEIGHT, Numeric(8, 3), nullable=False)
    price = Column(ColumnName.PRICE, Numeric(10, 2), nullable=False)
    quantity_stock = Column(ColumnName.QUANTITY_STOCK, Integer, nullable=True)
    manufacturing_time = Column(
        ColumnName.MANUFACTURING_TIME, SmallInteger, nullable=True
    )
    art_id = Column(
        ColumnName.ART_ID,
        Integer,
        ForeignKey(f"{TableName.ART}.{CtrColumnName.ID}"),
        nullable=False,
    )
    art_storage_id = Column(
        ColumnName.ART_STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )
    art_generation_id = Column(
        ColumnName.ART_GENERATION_ID,
        Integer,
        ForeignKey(f"{TableName.ART_GENERATION}.{CtrColumnName.ID}"),
        nullable=True,
    )
