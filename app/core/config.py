from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    base_url: str = "http://127.0.0.1:8000"

    code_length: int = 6

    database_url: str
    analytics_hash_salt: str = "change-this-salt"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()
