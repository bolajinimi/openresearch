from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Quisentrax"
    description: str = "Open Intelligence. Evidence-Driven Discovery."
    version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False
    database_url: str = (
        "postgresql+psycopg://quisentrax:local-development-only@localhost:5434/quisentrax"
    )

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )
