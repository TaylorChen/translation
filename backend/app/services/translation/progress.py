"""
Progress Tracking Service
"""
import json
from typing import Optional
from datetime import datetime

import redis.asyncio as redis

from app.core.config import settings


class ProgressService:
    """Service for tracking translation progress with Redis"""
    
    def __init__(self):
        self.redis: Optional[redis.Redis] = None
    
    async def connect(self):
        """Connect to Redis"""
        if not self.redis:
            self.redis = await redis.from_url(settings.redis_url)
    
    async def close(self):
        """Close Redis connection"""
        if self.redis:
            await self.redis.close()
    
    def _get_key(self, session_id: str) -> str:
        return f"translation:progress:{session_id}"
    
    async def save_progress(
        self,
        session_id: str,
        current_position: int,
        total_segments: int,
        status: str = "in_progress"
    ) -> None:
        """Save translation progress to Redis"""
        await self.connect()
        
        data = {
            "current": current_position,
            "total": total_segments,
            "status": status,
            "last_update": datetime.utcnow().isoformat()
        }
        
        await self.redis.set(
            self._get_key(session_id),
            json.dumps(data),
            ex=86400 * 7  # 7 days expiry
        )
    
    async def get_progress(self, session_id: str) -> Optional[dict]:
        """Get translation progress from Redis"""
        await self.connect()
        
        data = await self.redis.get(self._get_key(session_id))
        if data:
            return json.loads(data)
        return None
    
    async def delete_progress(self, session_id: str) -> None:
        """Delete progress data"""
        await self.connect()
        await self.redis.delete(self._get_key(session_id))
    
    async def pause_translation(self, session_id: str) -> None:
        """Mark translation as paused"""
        progress = await self.get_progress(session_id)
        if progress:
            progress["status"] = "paused"
            await self.redis.set(
                self._get_key(session_id),
                json.dumps(progress),
                ex=86400 * 7
            )
    
    async def get_resume_position(self, session_id: str) -> int:
        """Get position to resume translation from"""
        progress = await self.get_progress(session_id)
        if progress:
            return progress.get("current", 0)
        return 0


# Global instance
progress_service = ProgressService()
