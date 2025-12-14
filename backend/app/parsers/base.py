"""
Base Document Parser
"""
from abc import ABC, abstractmethod
from typing import List
from dataclasses import dataclass
from enum import Enum


class FormatType(str, Enum):
    """Format types for segments"""
    PARAGRAPH = "paragraph"
    HEADING1 = "heading1"
    HEADING2 = "heading2"
    HEADING3 = "heading3"
    BLOCKQUOTE = "blockquote"
    LIST = "list"
    CODE = "code"
    TABLE = "table"


# Keep old enum for backward compatibility
class SegmentType(str, Enum):
    TEXT = "text"
    HEADING = "heading"
    CODE = "code"
    LIST = "list"
    TABLE = "table"
    IMAGE = "image"


@dataclass
class TextSegment:
    """Parsed text segment"""
    id: str
    content: str  # Pure text content, no format markers
    segment_type: SegmentType
    position: int
    format_type: str = "paragraph"  # One of FormatType values
    metadata: dict = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}



class DocumentParser(ABC):
    """Base class for document parsers"""
    
    @abstractmethod
    async def parse(self, file_path: str) -> List[TextSegment]:
        """Parse document and return text segments"""
        pass
    
    @staticmethod
    def supports(file_type: str) -> bool:
        """Check if parser supports this file type"""
        return False
