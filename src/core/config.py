from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str

    ENVIRONMENT: str
    WORKDIR_PATH: str
    APP_NAME: Optional[str] = "APP"

    VERBOSE_LOGS: Optional[bool] = False

settings = Settings()
