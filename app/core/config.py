from pydantic_settings import BaseSettings, SettingsConfigDict


# loads environment variables and validates their data types during application startup
class Settings(BaseSettings):
    # postgresql connection settings
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    # configure environment file name, location and encoding
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


# create shared settings instance
settings = Settings()