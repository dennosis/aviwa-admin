from sqlalchemy import (
    Column,
    String,
    TIMESTAMP,
    func,
)
from core.constants import CtrColumnName


class AuditDateMixin:
    created_at = Column(
        CtrColumnName.CREATED_AT,
        TIMESTAMP,
        nullable=False,
        server_default=func.current_timestamp(),  # pylint: disable=not-callable
    )
    updated_at = Column(
        CtrColumnName.UPDATED_AT,
        TIMESTAMP,
        nullable=False,
        server_default=func.current_timestamp(),  # pylint: disable=not-callable
        onupdate=func.current_timestamp(),  # pylint: disable=not-callable
    )


class AuditMixin(AuditDateMixin):
    created_by = Column(CtrColumnName.CREATED_BY, String(255), nullable=True)
    updated_by = Column(CtrColumnName.UPDATED_BY, String(255), nullable=True)
