from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_env: str = "local"
    database_url: str = "sqlite+aiosqlite:///./media_jobs.db"
    api_key: str = "local-api-key"
    provider_token: str = "local-provider-token"
    log_level: str = "info"


settings = Settings()
