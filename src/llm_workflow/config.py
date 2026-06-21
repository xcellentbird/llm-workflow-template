"""Application settings loaded from the environment or a .env file."""

from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration.

    Attributes:
        llm_model: Model name as registered in the LiteLLM Gateway.
        llm_gateway_url: Base URL of the LiteLLM Gateway (default call path).
        llm_api_key: Key used to authenticate against the Gateway.
        batch_size: Number of documents processed concurrently per batch.
        max_attempts: Maximum attempts per provider call (retry budget).
    """

    model_config = SettingsConfigDict(env_prefix="LLMWF_", env_file=".env", extra="ignore")

    llm_model: str = "gpt-4o-mini"
    llm_gateway_url: str | None = None
    llm_api_key: str | None = None
    batch_size: int = 8
    max_attempts: int = 3


def get_settings() -> Settings:
    """Return settings loaded from the environment.

    Returns:
        A populated ``Settings`` instance.
    """
    return Settings()
