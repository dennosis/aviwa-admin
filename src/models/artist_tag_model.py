from sqlalchemy import Column, String, SmallInteger, ForeignKey, Text, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtistTag(Base, AuditMixin):
    __tablename__ = TableName.ARTIST_TAG
    artist_id = Column(
        ColumnName.ARTIST_ID,
        Integer,
        ForeignKey(f"{TableName.ARTIST}.{CtrColumnName.ID}"),
        nullable=False,
    )

    artist_tag_item_id = Column(
        ColumnName.ARTIST_TAG_ITEM_ID,
        Integer,
        ForeignKey(f"{TableName.ARTIST_TAG_ITEM}.{CtrColumnName.ID}"),
        nullable=False,
    )
