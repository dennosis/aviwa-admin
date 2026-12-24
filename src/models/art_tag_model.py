from sqlalchemy import Column, ForeignKey, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtTag(Base, AuditMixin):
    __tablename__ = TableName.ART_TAG
    art_id = Column(
        ColumnName.ART_ID,
        Integer,
        ForeignKey(f"{TableName.ART}.{CtrColumnName.ID}"),
        nullable=False,
    )

    art_tag_item_id = Column(
        ColumnName.ART_TAG_ITEM_ID,
        Integer,
        ForeignKey(f"{TableName.ART_TAG_ITEM}.{CtrColumnName.ID}"),
        nullable=False,
    )
