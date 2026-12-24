from sqlalchemy import Column, ForeignKey, Integer
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtGenerationSculptural(Base, AuditMixin):
    __tablename__ = TableName.ART_GENERATION_SCULPTURAL

    art_video_storage_id = Column(
        ColumnName.ART_VIDEO_STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )
