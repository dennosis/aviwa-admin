from sqlalchemy import Column, ForeignKey, Integer, Enum as SQLEnum
from models.base_model import Base
from models.audit_mixin import AuditMixin
from core.constants import TableName, ColumnName, CtrColumnName, GenerationType


class ArtGeneration(Base, AuditMixin):
    __tablename__ = TableName.ART_GENERATION

    art_storage_id = Column(
        ColumnName.ART_STORAGE_ID,
        Integer,
        ForeignKey(f"{TableName.STORAGE}.{CtrColumnName.ID}"),
        nullable=False,
    )

    generation_type: Column[int] = Column(
        ColumnName.GENERATION_TYPE,
        SQLEnum(GenerationType, native_enum=False, create_constraint=True),
        nullable=False,
    )
