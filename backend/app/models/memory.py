"""
Translation Memory Model
"""
from sqlalchemy import Column, String, Text, Integer, DateTime
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class TranslationMemory(Base):
    """Translation memory for caching translations"""
    __tablename__ = "translation_memory"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    source_hash = Column(String(64), index=True, nullable=False)
    source_text = Column(Text, nullable=False)
    target_text = Column(Text, nullable=False)
    source_lang = Column(String(10), nullable=False)
    target_lang = Column(String(10), nullable=False)
    hit_count = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())
