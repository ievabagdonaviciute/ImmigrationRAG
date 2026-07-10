"""Application configuration.

Settings are read from environment variables, with `.env` as the local
development source. Every other module that needs a config value (API
host/port, log level, and later the Anthropic key, Chroma path, etc.)
imports `get_settings()` instead of reading `os.environ` directly, so
there is exactly one place that defines what configuration exists.
"""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/app/config.py -> app/ -> backend/ -> repo root
REPO_ROOT = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "ImmigrationRAG"
    app_env: str = "development"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    log_level: str = "INFO"

    # Ingestion (Milestone 2)
    data_raw_dir: Path = REPO_ROOT / "data" / "raw"
    data_processed_dir: Path = REPO_ROOT / "data" / "processed"
    ingestion_user_agent: str = (
        "ImmigrationRAG-PortfolioProject/0.1 "
        "(+https://github.com/ievabagdonaviciute/ImmigrationRAG)"
    )
    uscis_crawl_delay_seconds: float = 10.0
    chunk_size_chars: int = 1000
    chunk_overlap_chars: int = 150


@lru_cache
def get_settings() -> Settings:
    """Return the process-wide Settings instance.

    lru_cache makes this a singleton: the .env file is parsed once per
    process instead of on every call site.
    """
    return Settings()
