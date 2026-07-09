"""Application configuration.

Settings are read from environment variables, with `.env` as the local
development source. Every other module that needs a config value (API
host/port, log level, and later the Anthropic key, Chroma path, etc.)
imports `get_settings()` instead of reading `os.environ` directly, so
there is exactly one place that defines what configuration exists.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "ImmigrationRAG"
    app_env: str = "development"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Return the process-wide Settings instance.

    lru_cache makes this a singleton: the .env file is parsed once per
    process instead of on every call site.
    """
    return Settings()
