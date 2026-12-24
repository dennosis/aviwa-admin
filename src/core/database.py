from typing import Generator, Optional
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session
from core.config import settings

ENGINE: Optional[Engine] = None
SESSION_LOCAL: Optional[sessionmaker] = None


def init_db():
    global ENGINE, SESSION_LOCAL
    ENGINE = create_engine(
        settings.DATABASE_URL,
        pool_size=10,
        max_overflow=20,
        pool_timeout=30,
        pool_pre_ping=True,
    )
    SESSION_LOCAL = sessionmaker(autocommit=False, autoflush=False, bind=ENGINE)


def get_db() -> Generator[Session, None, None]:
    db = SESSION_LOCAL()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def close_db():
    ENGINE.dispose()
