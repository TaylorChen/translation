"""
PDF Parser
"""
from typing import List
import uuid
import re

from app.parsers.base import DocumentParser, TextSegment, SegmentType, FormatType


def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences using common sentence endings."""
    # Handle common abbreviations to avoid false splits
    text = text.replace("Dr.", "Dr@")
    text = text.replace("Mr.", "Mr@")
    text = text.replace("Mrs.", "Mrs@")
    text = text.replace("Ms.", "Ms@")
    text = text.replace("Prof.", "Prof@")
    text = text.replace("Inc.", "Inc@")
    text = text.replace("Ltd.", "Ltd@")
    text = text.replace("e.g.", "e@g@")
    text = text.replace("i.e.", "i@e@")
    text = text.replace("etc.", "etc@")
    text = text.replace("vs.", "vs@")
    text = text.replace("Fig.", "Fig@")
    text = text.replace("al.", "al@")
    
    # Split on sentence-ending punctuation followed by space and capital letter
    # or end of string
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z])', text)
    
    # Restore abbreviations
    result = []
    for s in sentences:
        s = s.replace("Dr@", "Dr.")
        s = s.replace("Mr@", "Mr.")
        s = s.replace("Mrs@", "Mrs.")
        s = s.replace("Ms@", "Ms.")
        s = s.replace("Prof@", "Prof.")
        s = s.replace("Inc@", "Inc.")
        s = s.replace("Ltd@", "Ltd.")
        s = s.replace("e@g@", "e.g.")
        s = s.replace("i@e@", "i.e.")
        s = s.replace("etc@", "etc.")
        s = s.replace("vs@", "vs.")
        s = s.replace("Fig@", "Fig.")
        s = s.replace("al@", "al.")
        s = s.strip()
        if s:
            result.append(s)
    
    return result


class PDFParser(DocumentParser):
    """Parse PDF files"""
    
    async def parse(self, file_path: str) -> List[TextSegment]:
        """Parse PDF file - splits into sentences for precise highlighting"""
        import fitz  # PyMuPDF
        
        segments = []
        position = 0
        
        doc = fitz.open(file_path)
        
        for page_num, page in enumerate(doc):
            # Extract text blocks
            blocks = page.get_text("blocks")
            
            for block in blocks:
                # block format: (x0, y0, x1, y1, text, block_no, block_type)
                if len(block) >= 5:
                    text = block[4]
                    block_type = block[6] if len(block) > 6 else 0
                    
                    # Skip image blocks (type 1)
                    if block_type == 1:
                        continue
                    
                    # Clean text - replace newlines with spaces
                    text = text.replace('\n', ' ').strip()
                    if not text or len(text) < 10:  # Skip very short texts
                        continue
                    
                    # Determine format type based on text characteristics
                    format_type = FormatType.PARAGRAPH.value
                    segment_type = SegmentType.TEXT
                    
                    # Check if it looks like a heading (short, possibly numbered)
                    if len(text) < 100 and (
                        re.match(r'^\d+\.?\s+[A-Z]', text) or  # "1 Introduction" or "1. Introduction"
                        text.isupper() or  # ALL CAPS
                        (len(text) < 50 and not text.endswith('.'))  # Short without period
                    ):
                        format_type = FormatType.HEADING2.value
                        segment_type = SegmentType.HEADING
                        # Don't split headings
                        segments.append(TextSegment(
                            id=str(uuid.uuid4()),
                            content=text,
                            segment_type=segment_type,
                            position=position,
                            format_type=format_type,
                            metadata={"page": page_num + 1}
                        ))
                        position += 1
                        continue
                    
                    # Split paragraph into sentences
                    sentences = split_into_sentences(text)
                    
                    for sentence in sentences:
                        if len(sentence) < 5:  # Skip very short fragments
                            continue
                        
                        segments.append(TextSegment(
                            id=str(uuid.uuid4()),
                            content=sentence,
                            segment_type=segment_type,
                            position=position,
                            format_type=format_type,
                            metadata={"page": page_num + 1}
                        ))
                        position += 1
        
        doc.close()
        return segments
    
    @staticmethod
    def supports(file_type: str) -> bool:
        return file_type == ".pdf"

