"""
Application Configuration
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os
from pathlib import Path


class Settings(BaseSettings):
    """Application settings"""
    
    # Database
    database_url: str = "sqlite+aiosqlite:///./data/translation.db"
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # File Storage
    upload_dir: str = "./data/uploads"
    export_dir: str = "./data/exports"
    max_file_size: int = 52428800  # 50MB
    
    # AI Providers
    zhipu_api_key: Optional[str] = None
    qwen_api_key: Optional[str] = None
    deepseek_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    moonshot_api_key: Optional[str] = None
    
    # Default AI Provider priority
    ai_provider_priority: list = ["zhipu", "qwen", "deepseek", "openai"]
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    
    class Config:
        # Find .env file in project root (parent of backend)
        env_file = str(Path(__file__).parent.parent.parent.parent / ".env")
        env_file_encoding = "utf-8"
        extra = "ignore"


settings = Settings()

# Ensure directories exist
os.makedirs(settings.upload_dir, exist_ok=True)
os.makedirs(settings.export_dir, exist_ok=True)

