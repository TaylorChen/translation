"""
Translation Segment Model
"""
from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class TranslationSegment(Base):
    """Translation segment model"""
    __tablename__ = "translation_segments"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String(36), ForeignKey("translation_sessions.id"), nullable=False)
    position = Column(Integer, nullable=False)
    source_text = Column(Text, nullable=False)  # Pure text, no format markers
    target_text = Column(Text, nullable=True)   # Pure text, no format markers
    format_type = Column(String(20), default="paragraph")  # heading1, heading2, paragraph, blockquote, list, code
    status = Column(String(20), default="pending")
    created_at = Column(DateTime, server_default=func.now())

