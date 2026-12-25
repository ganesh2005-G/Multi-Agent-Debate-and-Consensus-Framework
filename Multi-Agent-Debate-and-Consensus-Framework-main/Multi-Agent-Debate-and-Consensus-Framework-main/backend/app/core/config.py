import os
import secrets

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Multi-Agent Debate-and-Consensus Framework"
    API_V1_STR: str = "/api/v1"

    # Supply a stable high-entropy value through the environment for
    # deployments. The generated value is only suitable for local use.
    SECRET_KEY: str = Field(default_factory=lambda: secrets.token_urlsafe(32))
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7

    DATABASE_URL: str = "sqlite:///./debate.db"
    OPENAI_API_KEY: str = ""

    UPLOAD_DIR: str = "uploads"
    VECTOR_DB_DIR: str = "vector_db"

    class Config:
        case_sensitive = True


settings = Settings()

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.VECTOR_DB_DIR, exist_ok=True)
