"""
Markdown Parser
"""
from typing import List
import uuid
import mistune

from app.parsers.base import DocumentParser, TextSegment, SegmentType


class MarkdownParser(DocumentParser):
    """Parse Markdown files"""
    
    async def parse(self, file_path: str) -> List[TextSegment]:
        """Parse markdown file"""
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        segments = []
        lines = content.split("\n")
        current_block = []
        current_type = SegmentType.TEXT
        position = 0
        
        in_code_block = False
        
        for line in lines:
            # Code block detection
            if line.startswith("```"):
                if in_code_block:
                    # End code block
                    current_block.append(line)
                    segments.append(TextSegment(
                        id=str(uuid.uuid4()),
                        content="\n".join(current_block),
                        segment_type=SegmentType.CODE,
                        position=position
                    ))
                    position += 1
                    current_block = []
                    in_code_block = False
                else:
                    # Start code block
                    if current_block:
                        segments.append(TextSegment(
                            id=str(uuid.uuid4()),
                            content="\n".join(current_block),
                            segment_type=current_type,
                            position=position
                        ))
                        position += 1
                        current_block = []
                    current_block.append(line)
                    in_code_block = True
                continue
            
            if in_code_block:
                current_block.append(line)
                continue
            
            # Heading detection
            if line.startswith("#"):
                if current_block:
                    segments.append(TextSegment(
                        id=str(uuid.uuid4()),
                        content="\n".join(current_block),
                        segment_type=current_type,
                        position=position
                    ))
                    position += 1
                    current_block = []
                
                segments.append(TextSegment(
                    id=str(uuid.uuid4()),
                    content=line,
                    segment_type=SegmentType.HEADING,
                    position=position
                ))
                position += 1
                current_type = SegmentType.TEXT
                continue
            
            # Empty line - paragraph break
            if not line.strip():
                if current_block:
                    segments.append(TextSegment(
                        id=str(uuid.uuid4()),
                        content="\n".join(current_block),
                        segment_type=current_type,
                        position=position
                    ))
                    position += 1
                    current_block = []
                continue
            
            current_block.append(line)
        
        # Handle remaining content
        if current_block:
            segments.append(TextSegment(
                id=str(uuid.uuid4()),
                content="\n".join(current_block),
                segment_type=current_type,
                position=position
            ))
        
        return segments
    
    @staticmethod
    def supports(file_type: str) -> bool:
        return file_type in [".md", ".markdown"]
