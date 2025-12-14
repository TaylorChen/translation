"""
Word Document Parser
"""
from typing import List
import uuid

from app.parsers.base import DocumentParser, TextSegment, SegmentType


class WordParser(DocumentParser):
    """Parse Word documents (.docx)"""
    
    async def parse(self, file_path: str) -> List[TextSegment]:
        """Parse Word document"""
        from docx import Document
        
        segments = []
        position = 0
        
        doc = Document(file_path)
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
            
            # Detect heading
            segment_type = SegmentType.TEXT
            if para.style and para.style.name.startswith("Heading"):
                segment_type = SegmentType.HEADING
            
            segments.append(TextSegment(
                id=str(uuid.uuid4()),
                content=text,
                segment_type=segment_type,
                position=position
            ))
            position += 1
        
        # Handle tables
        for table in doc.tables:
            table_text = []
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells)
                table_text.append(row_text)
            
            if table_text:
                segments.append(TextSegment(
                    id=str(uuid.uuid4()),
                    content="\n".join(table_text),
                    segment_type=SegmentType.TABLE,
                    position=position
                ))
                position += 1
        
        return segments
    
    @staticmethod
    def supports(file_type: str) -> bool:
        return file_type in [".docx", ".doc"]
