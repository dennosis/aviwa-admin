from sqlalchemy import Column, ForeignKey, Numeric, Integer, JSON
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName


class ArtGenerationPictorial(Base, AuditMixin):
    __tablename__ = TableName.ART_GENERATION_PICTORIAL

    width = Column(ColumnName.WIDTH, Numeric(8, 2), nullable=False)
    height = Column(ColumnName.HEIGHT, Numeric(8, 2), nullable=False)
    depth = Column(ColumnName.DEPTH, Numeric(8, 2), nullable=False)

    art_image_storage_id = Column(
        ColumnName.ART_IMAGE_STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )

    frame_texture_storage_id = Column(
        ColumnName.FRAME_TEXTURE_STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )

    frame_profile_path = Column(
        ColumnName.FRAME_PROFILE_PATH,
        JSON,
        nullable=False,
    )
