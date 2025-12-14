"""
Translation Engine
"""
from typing import AsyncGenerator, Optional, List
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import logging

from app.core.config import settings
from app.core.database import async_session
from app.models.session import TranslationSession, SessionStatus
from app.models.segment import TranslationSegment
from app.services.translation.providers.base import TranslationProvider
from app.services.translation.providers.zhipu import ZhipuProvider
from app.services.translation.providers.qwen import QwenProvider
from app.services.translation.providers.deepseek import DeepSeekProvider
from app.services.translation.providers.openai import OpenAIProvider
from app.services.translation.memory import MemoryService
from app.services.translation.progress import progress_service

logger = logging.getLogger(__name__)



class TranslationChunk(BaseModel):
    """Translation chunk for streaming"""
    type: str = "chunk"  # chunk, progress, complete, error, info
    segment_id: str = ""
    position: int = 0
    content: str = ""
    progress: float = 0
    error: Optional[str] = None
    model: Optional[str] = None  # Current model being used


class TranslationEngine:
    """Translation engine with fallback support and memory"""
    
    def __init__(self, provider_priority: Optional[List[str]] = None):
        self.provider_priority = provider_priority or settings.ai_provider_priority
        
        self.providers: dict[str, TranslationProvider] = {}
        
        # Initialize available providers
        if settings.zhipu_api_key:
            self.providers["zhipu"] = ZhipuProvider(settings.zhipu_api_key)
        if settings.qwen_api_key:
            self.providers["qwen"] = QwenProvider(settings.qwen_api_key)
        if settings.deepseek_api_key:
            self.providers["deepseek"] = DeepSeekProvider(settings.deepseek_api_key)
        if settings.openai_api_key:
            self.providers["openai"] = OpenAIProvider(settings.openai_api_key)
    
    async def translate(
        self,
        text: str,
        source_lang: str = "auto",
        target_lang: str = "zh",
        db: Optional[AsyncSession] = None
    ) -> str:
        """Translate text with fallback and memory"""
        # Check memory first
        if db:
            memory_service = MemoryService(db)
            cached = await memory_service.get_translation(text, source_lang, target_lang)
            if cached:
                logger.info("Translation found in memory")
                return cached
        
        # Translate with providers
        errors = []
        result = None
        
        for provider_name in self.provider_priority:
            provider = self.providers.get(provider_name)
            if not provider:
                continue
            
            try:
                result = await provider.translate(text, source_lang, target_lang)
                break
            except Exception as e:
                logger.warning(f"Provider {provider_name} failed: {e}")
                errors.append((provider_name, str(e)))
                continue
        
        if not result:
            raise Exception(f"All providers failed: {errors}")
        
        # Save to memory
        if db:
            await memory_service.save_translation(text, result, source_lang, target_lang)
        
        return result
    
    async def translate_stream_with_model(
        self,
        text: str,
        source_lang: str = "auto",
        target_lang: str = "zh"
    ) -> tuple[AsyncGenerator[str, None], str]:
        """Stream translate text and return model name"""
        for provider_name in self.provider_priority:
            provider = self.providers.get(provider_name)
            if not provider:
                continue
            
            try:
                # Test if provider works by starting the stream
                async def stream_wrapper():
                    async for chunk in provider.translate_stream(text, source_lang, target_lang):
                        yield chunk
                return stream_wrapper(), provider_name
            except Exception as e:
                logger.warning(f"Provider {provider_name} failed: {e}")
                continue
        
        raise Exception("All providers failed")
    
    async def translate_stream(
        self,
        text: str,
        source_lang: str = "auto",
        target_lang: str = "zh"
    ) -> AsyncGenerator[str, None]:
        """Stream translate text"""
        for provider_name in self.provider_priority:
            provider = self.providers.get(provider_name)
            if not provider:
                continue
            
            try:
                async for chunk in provider.translate_stream(text, source_lang, target_lang):
                    yield chunk
                return
            except Exception as e:
                logger.warning(f"Provider {provider_name} failed: {e}")
                continue
        
        raise Exception("All providers failed")
    
    async def translate_session(
        self,
        session_id: str,
        resume_from: Optional[int] = None
    ) -> AsyncGenerator[TranslationChunk, None]:
        """Translate a session with streaming and progress tracking"""
        async with async_session() as db:
            # Get session
            session = await db.get(TranslationSession, session_id)
            if not session:
                yield TranslationChunk(type="error", error="Session not found")
                return
            
            # Get segments
            result = await db.execute(
                select(TranslationSegment)
                .where(TranslationSegment.session_id == session_id)
                .order_by(TranslationSegment.position)
            )
            segments = result.scalars().all()
            
            if not segments:
                yield TranslationChunk(type="error", error="No segments found")
                return
            
            # Determine start position
            start_pos = resume_from if resume_from is not None else session.current_position
            total = len(segments)
            
            # Update session status
            session.status = SessionStatus.IN_PROGRESS.value
            await db.commit()
            
            memory_service = MemoryService(db)
            
            # Determine which model will be used
            current_model = None
            for provider_name in self.provider_priority:
                if provider_name in self.providers:
                    current_model = provider_name
                    break
            
            # Send model info first
            if current_model:
                model_display_names = {
                    "zhipu": "智谱 GLM-4",
                    "qwen": "通义千问",
                    "deepseek": "DeepSeek",
                    "openai": "OpenAI GPT-4"
                }
                yield TranslationChunk(
                    type="info",
                    content=f"使用模型: {model_display_names.get(current_model, current_model)}",
                    model=current_model
                )
            
            # Translate each segment
            for i, segment in enumerate(segments[start_pos:], start=start_pos):
                # Check if already translated
                if segment.target_text and segment.status == "completed":
                    yield TranslationChunk(
                        type="chunk",
                        segment_id=segment.id,
                        position=i,
                        content=segment.target_text,
                        progress=(i + 1) / total * 100
                    )
                    continue
                
                # Check memory
                cached = await memory_service.get_translation(
                    segment.source_text,
                    session.source_lang,
                    session.target_lang
                )
                
                if cached:
                    segment.target_text = cached
                    segment.status = "completed"
                    session.current_position = i + 1
                    await db.commit()
                    
                    # Yield cached translation with segment info
                    yield TranslationChunk(
                        type="segment",
                        segment_id=segment.id,
                        position=i,
                        content=cached,
                        progress=(i + 1) / total * 100
                    )
                    continue
                
                # Stream translate pure text content (format is handled by frontend)
                translated_text = ""
                try:
                    async for chunk in self.translate_stream(
                        segment.source_text,  # Pure text, no format markers
                        session.source_lang,
                        session.target_lang
                    ):
                        translated_text += chunk
                        yield TranslationChunk(
                            type="chunk",
                            segment_id=segment.id,
                            position=i,
                            content=chunk,
                            progress=(i + 0.5) / total * 100
                        )
                    
                    # Notify segment complete
                    yield TranslationChunk(
                        type="segment_complete",
                        segment_id=segment.id,
                        position=i,
                        content="",
                        progress=(i + 0.9) / total * 100
                    )
                    
                    # Save result
                    segment.target_text = translated_text
                    segment.status = "completed"
                    session.current_position = i + 1
                    await db.commit()
                    
                    # Save to memory
                    await memory_service.save_translation(
                        segment.source_text,
                        translated_text,
                        session.source_lang,
                        session.target_lang
                    )
                    
                    # Update progress in Redis
                    await progress_service.save_progress(
                        session_id, i + 1, total, "in_progress"
                    )
                    
                    yield TranslationChunk(
                        type="progress",
                        position=i,
                        progress=(i + 1) / total * 100
                    )
                    
                except Exception as e:
                    logger.error(f"Translation failed for segment {i}: {e}")
                    yield TranslationChunk(
                        type="error",
                        segment_id=segment.id,
                        position=i,
                        error=str(e)
                    )
                    # Continue with next segment
            
            # Mark complete
            session.status = SessionStatus.COMPLETED.value
            await db.commit()
            await progress_service.save_progress(session_id, total, total, "completed")
            
            yield TranslationChunk(type="complete", progress=100)
