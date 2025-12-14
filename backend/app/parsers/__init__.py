"""
Parsers module
"""
from app.parsers.base import DocumentParser, TextSegment, SegmentType
from app.parsers.markdown_parser import MarkdownParser
from app.parsers.pdf_parser import PDFParser
from app.parsers.word_parser import WordParser
from app.parsers.url_parser import URLParser


def get_parser(file_type: str) -> DocumentParser:
    """Get appropriate parser for file type"""
    parsers = [MarkdownParser, PDFParser, WordParser, URLParser]
    
    for parser_class in parsers:
        if parser_class.supports(file_type):
            return parser_class()
    
    # Default to text parser (treat as plain text)
    return MarkdownParser()


__all__ = [
    "DocumentParser",
    "TextSegment",
    "SegmentType",
    "MarkdownParser",
    "PDFParser",
    "WordParser",
    "URLParser",
    "get_parser",
]
