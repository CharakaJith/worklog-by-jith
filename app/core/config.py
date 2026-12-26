from pydantic import PositiveInt
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.constants.logger_constants import (
    DEFAULT_LOG_DIRECTORY,
    DEFAULT_LOG_RETENTION_DAYS,
)
from app.enums.log_level import LogLevel


class Settings(BaseSettings):
    """
    loads environment variables and validates their data types during application startup
    """

    # postgresql connection settings
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    # Application logging configuration
    LOG_LEVEL: LogLevel = LogLevel.INFO
    LOG_DIRECTORY: str = DEFAULT_LOG_DIRECTORY
    LOG_RETENTION_DAYS: PositiveInt = DEFAULT_LOG_RETENTION_DAYS

    # env file configuration
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="forbid"
    )


# create shared settings instance
settings = Settings()