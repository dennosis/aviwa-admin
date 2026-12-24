from pydantic_settings import BaseSettings


class AuthSettings(BaseSettings):
    SOE_AUTH_URL: str
    SOE_API_URL: str
    SOE_API_SYSTEM_ACRONYM: str


auth_settings = AuthSettings()
