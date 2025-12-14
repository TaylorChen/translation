"""
Base Translation Provider
"""
from abc import ABC, abstractmethod
from typing import AsyncGenerator


class TranslationProvider(ABC):
    """Base class for translation providers"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
    
    @abstractmethod
    async def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> str:
        """Translate text"""
        pass
    
    @abstractmethod
    async def translate_stream(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> AsyncGenerator[str, None]:
        """Stream translate text"""
        pass
    
    def get_prompt(self, text: str, source_lang: str, target_lang: str) -> str:
        """Generate translation prompt with strict constraints"""
        lang_names = {
            "zh": "中文",
            "en": "English",
            "ja": "日本語",
            "ko": "한국어",
            "fr": "Français",
            "de": "Deutsch",
            "es": "Español",
            "ru": "Русский",
            "ar": "العربية",
            "pt": "Português",
            "it": "Italiano",
            "th": "ไทย",
            "vi": "Tiếng Việt",
            "auto": "auto"
        }
        
        target_name = lang_names.get(target_lang, target_lang)
        
        # Use system-style prompt with strict constraints
        return f"""请将以下内容翻译成{target_name}。

要求：
- 只输出翻译后的内容，不要包含原文
- 不要添加任何解释、说明或注释
- 保持原文的格式和标点

原文：
{text}

翻译："""


