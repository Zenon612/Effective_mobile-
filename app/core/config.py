from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra='ignore'
    )

    app_name: str = Field(...,  validation_alias='APP_NAME')
    app_version: str = Field(..., validation_alias='APP_VERSION')
    algorithm: str = Field(..., validation_alias='ALGORITHM')
    database_url: str = Field(..., validation_alias='DATABASE_URL')
    secret_key: str = Field(..., validation_alias='SECRET_KEY')
    access_token_expire_minutes: int = Field(..., validation_alias='ACCESS_TOKEN_EXPIRE_MINUTES')
    refresh_token_expire_days: int = Field(..., validation_alias='REFRESH_TOKEN_EXPIRE_DAYS')
    debug: bool = Field(default=False, validation_alias='DEBUG')

settings = Settings()
