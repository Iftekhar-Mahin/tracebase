import os
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # App Settings
    APP_NAME: str = "Tracebase"
    DEBUG: bool = True
    API_V1_STR: str = "/api/v1"
    
    # Database Settings
    # Default to local SQLite database if Postgres is not available
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./tracebase.db")
    
    # Git Storage
    # Location where we can cache repository details if needed
    STORAGE_DIR: str = os.getenv("STORAGE_DIR", "./storage")

    class Config:
        case_sensitive = True

settings = Settings()

# Ensure storage directory exists
os.makedirs(settings.STORAGE_DIR, exist_ok=True)
