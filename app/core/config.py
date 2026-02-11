from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import List


class Settings(BaseSettings):
    # -------------------------
    # App
    # -------------------------
    APP_NAME: str = "KTLUXE Admin API"
    ENV: str = "development"
    DEBUG: bool = True

    # -------------------------
    # Database
    # -------------------------
    DATABASE_URL: str

    # -------------------------
    # Cloudinary
    # -------------------------
    CLOUDINARY_CLOUD_NAME: str
    CLOUDINARY_API_KEY: str
    CLOUDINARY_API_SECRET: str

    # -------------------------
    # Security
    # -------------------------
    SECRET_KEY: str = "change-me"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    # -------------------------
    # CORS
    # -------------------------
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "https://ktluxehair.com",
    ]

    # -------------------------
    # Stripe
    # -------------------------
    STRIPE_SECRET_KEY: str | None = None
    STRIPE_WEBHOOK_SECRET: str | None = None

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


@lru_cache
def get_settings() -> Settings:
    return Settings()
