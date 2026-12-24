from sqlalchemy import (
    Column,
    Integer,
)
from sqlalchemy.orm import DeclarativeBase
from core.constants import CtrColumnName


class Base(DeclarativeBase):
    id = Column(CtrColumnName.ID, Integer, primary_key=True, index=True)
