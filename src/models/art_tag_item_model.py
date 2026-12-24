from sqlalchemy import Column, String, SmallInteger, ForeignKey, Text, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtTagItem(Base, AuditMixin):
    __tablename__ = TableName.ART_TAG_ITEM

    name = Column(ColumnName.NAME, String(255), nullable=False)
    description = Column(ColumnName.DESCRIPTION, Text, nullable=False)
    art_tag_category_id = Column(
        ColumnName.ART_TAG_CATEGORY_ID,
        Integer,
        ForeignKey(f"{TableName.ART_TAG_CATEGORY}.{CtrColumnName.ID}"),
        nullable=False,
    )
    order = Column(ColumnName.ORDER, SmallInteger, nullable=False)
