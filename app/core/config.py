
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SECRET_KEY: str = Field(..., description="JWT signing key")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    APP_ENV: str = "dev"
    # Lee .env automáticamente
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()

