from datetime import datetime
from pydantic import BaseModel


class AuditDateSchema(BaseModel):
    created_at: datetime
    updated_at: datetime


class AuditSchema(AuditDateSchema):
    created_by: str
    updated_by: str
