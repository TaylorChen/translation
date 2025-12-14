"""
URL/Web Page Parser - Markdown Format
"""
from typing import List
import uuid
import httpx
from bs4 import BeautifulSoup
import html2text
import re

from app.parsers.base import DocumentParser, TextSegment, SegmentType, FormatType


class URLParser(DocumentParser):
    """Parse web pages to Markdown format"""
    
    def __init__(self):
        # Configure html2text for better Markdown output
        self.h2t = html2text.HTML2Text()
        self.h2t.ignore_links = False
        self.h2t.ignore_images = False
        self.h2t.ignore_emphasis = False
        self.h2t.body_width = 0  # Don't wrap lines
        self.h2t.unicode_snob = True
        self.h2t.skip_internal_links = True
        self.h2t.inline_links = True
        self.h2t.protect_links = True
        self.h2t.ignore_tables = False
    
    async def parse(self, url: str) -> List[TextSegment]:
        """Parse web page - converts to Markdown for rich formatting"""
        segments = []
        position = 0
        
        # Use browser-like headers
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url, follow_redirects=True, timeout=30, headers=headers)
            response.raise_for_status()
            html = response.text
        
        soup = BeautifulSoup(html, "html.parser")
        
        # Remove unwanted elements
        for element in soup(["script", "style", "nav", "footer", "header", "aside", "noscript", "iframe", "form"]):
            element.decompose()
        
        # Try to find main content
        main_content = None
        for selector in ["article", "main", "[role='main']", ".content", "#content", ".post-content", ".article-content", ".entry-content"]:
            main_content = soup.select_one(selector)
            if main_content:
                break
        
        if not main_content:
            main_content = soup.find("body") or soup
        
        # Convert to Markdown
        markdown_content = self.h2t.handle(str(main_content))
        
        # Split by paragraphs (double newlines) and process
        paragraphs = re.split(r'\n\n+', markdown_content)
        
        for para in paragraphs:
            para = para.strip()
            if not para or len(para) < 3:
                continue
            
            # Determine format type from Markdown markers
            format_type, segment_type = self._detect_format(para)
            
            segments.append(TextSegment(
                id=str(uuid.uuid4()),
                content=para,  # Keep Markdown format
                segment_type=segment_type,
                position=position,
                format_type=format_type,
                metadata={"source": "markdown"}
            ))
            position += 1
        
        # If no content extracted, add warning
        if not segments:
            segments.append(TextSegment(
                id=str(uuid.uuid4()),
                content="⚠️ 此网页可能使用 JavaScript 动态加载内容，无法完整提取。请尝试 'PDF 导出' 或复制粘贴内容。",
                segment_type=SegmentType.TEXT,
                position=0,
                format_type=FormatType.PARAGRAPH.value,
                metadata={"tag": "warning"}
            ))
        
        return segments
    
    def _detect_format(self, text: str) -> tuple[str, SegmentType]:
        """Detect format type from Markdown markers"""
        # Heading detection
        if text.startswith('# '):
            return FormatType.HEADING1.value, SegmentType.HEADING
        if text.startswith('## '):
            return FormatType.HEADING2.value, SegmentType.HEADING
        if text.startswith('### ') or text.startswith('#### '):
            return FormatType.HEADING3.value, SegmentType.HEADING
        
        # Blockquote
        if text.startswith('> '):
            return FormatType.BLOCKQUOTE.value, SegmentType.TEXT
        
        # List
        if re.match(r'^[\*\-\+]\s', text) or re.match(r'^\d+\.\s', text):
            return FormatType.LIST.value, SegmentType.LIST
        
        # Code block
        if text.startswith('```') or text.startswith('    '):
            return FormatType.CODE.value, SegmentType.CODE
        
        return FormatType.PARAGRAPH.value, SegmentType.TEXT
    
    @staticmethod
    def supports(file_type: str) -> bool:
        return file_type == "url"
