"""
Translation Memory Service
"""
import hashlib
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.memory import TranslationMemory


class MemoryService:
    """Translation memory service for caching and reusing translations"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    @staticmethod
    def hash_text(text: str) -> str:
        """Generate hash for text"""
        return hashlib.sha256(text.encode()).hexdigest()
    
    async def get_translation(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> Optional[str]:
        """Get cached translation if exists"""
        text_hash = self.hash_text(text)
        
        result = await self.db.execute(
            select(TranslationMemory).where(
                TranslationMemory.source_hash == text_hash,
                TranslationMemory.source_lang == source_lang,
                TranslationMemory.target_lang == target_lang
            )
        )
        memory = result.scalar_one_or_none()
        
        if memory:
            # Update hit count
            memory.hit_count += 1
            await self.db.commit()
            return memory.target_text
        
        return None
    
    async def save_translation(
        self,
        source_text: str,
        target_text: str,
        source_lang: str,
        target_lang: str
    ) -> None:
        """Save translation to memory"""
        text_hash = self.hash_text(source_text)
        
        # Check if already exists
        result = await self.db.execute(
            select(TranslationMemory).where(
                TranslationMemory.source_hash == text_hash,
                TranslationMemory.source_lang == source_lang,
                TranslationMemory.target_lang == target_lang
            )
        )
        existing = result.scalar_one_or_none()
        
        if existing:
            # Update existing
            existing.target_text = target_text
            existing.hit_count += 1
        else:
            # Create new
            memory = TranslationMemory(
                source_hash=text_hash,
                source_text=source_text,
                target_text=target_text,
                source_lang=source_lang,
                target_lang=target_lang
            )
            self.db.add(memory)
        
        await self.db.commit()
    
    async def get_similar_translations(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
        limit: int = 5
    ) -> list:
        """Get similar translations (simple implementation)"""
        # For now, just return exact matches
        # TODO: Implement fuzzy matching with vector similarity
        result = await self.db.execute(
            select(TranslationMemory).where(
                TranslationMemory.source_lang == source_lang,
                TranslationMemory.target_lang == target_lang
            ).order_by(TranslationMemory.hit_count.desc()).limit(limit)
        )
        return result.scalars().all()
