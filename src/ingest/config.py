from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Startup configuration validated from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: Literal["dev", "staging", "prod"] = Field(
        default="dev",
        validation_alias="APP_ENV",
    )
    app_data_dir: Path = Field(
        default=Path("./data"),
        validation_alias="APP_DATA_DIR",
    )
    app_max_upload_mb: int = Field(
        default=10,
        gt=0,
        validation_alias="APP_MAX_UPLOAD_MB",
    )


def load_settings() -> Settings:
    """Load and validate application settings."""
    return Settings()