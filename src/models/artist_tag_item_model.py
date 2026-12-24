from sqlalchemy import Column, String, SmallInteger, ForeignKey, Text, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtistTagItem(Base, AuditMixin):
    __tablename__ = TableName.ARTIST_TAG_ITEM

    name = Column(ColumnName.NAME, String(255), nullable=False)
    description = Column(ColumnName.DESCRIPTION, Text, nullable=False)
    artist_tag_category_id = Column(
        ColumnName.ARTIST_TAG_CATEGORY_ID,
        Integer,
        ForeignKey(f"{TableName.ARTIST_TAG_CATEGORY}.{CtrColumnName.ID}"),
        nullable=False,
    )
    order = Column(ColumnName.ORDER, SmallInteger, nullable=False)
