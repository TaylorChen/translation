"""
Translation API - FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.api import translate, history
from app.core.config import settings
from app.core.database import create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    await create_tables()
    yield
    # Shutdown


app = FastAPI(
    title="Translation API",
    description="AI 翻译平台 API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(translate.router, prefix="/api/v1/translate", tags=["translate"])
app.include_router(history.router, prefix="/api/v1/history", tags=["history"])


@app.get("/")
async def root():
    return {"message": "Translation API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/api/v1/settings")
async def get_settings():
    """Get API configuration status"""
    def is_configured(key: str | None) -> bool:
        """Check if API key is properly configured (not empty, not placeholder)"""
        if not key:
            return False
        # Exclude common placeholder values
        placeholders = ["your_", "xxx", "sk-xxx", "api_key", "placeholder", "test"]
        key_lower = key.lower()
        return not any(p in key_lower for p in placeholders)
    
    return {
        "zhipu_configured": is_configured(settings.zhipu_api_key),
        "deepseek_configured": is_configured(settings.deepseek_api_key),
        "qwen_configured": is_configured(settings.qwen_api_key),
        "openai_configured": is_configured(settings.openai_api_key),
        "provider_priority": settings.ai_provider_priority,
    }


from pydantic import BaseModel
import json
import os

class PriorityUpdate(BaseModel):
    priority: list[str]

# Config file path for persistent settings
CONFIG_FILE = "./data/config.json"

def load_config():
    """Load config from file"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_config(config: dict):
    """Save config to file"""
    os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

# Load saved config on startup
_saved_config = load_config()
if "provider_priority" in _saved_config:
    settings.ai_provider_priority = _saved_config["provider_priority"]


@app.post("/api/v1/settings/priority")
async def update_priority(data: PriorityUpdate):
    """Update model priority order"""
    valid_providers = ["zhipu", "qwen", "deepseek", "openai"]
    
    # Validate all providers are valid
    for p in data.priority:
        if p not in valid_providers:
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail=f"Invalid provider: {p}")
    
    # Update settings
    settings.ai_provider_priority = data.priority
    
    # Save to config file
    config = load_config()
    config["provider_priority"] = data.priority
    save_config(config)
    
    return {"status": "success", "priority": data.priority}
