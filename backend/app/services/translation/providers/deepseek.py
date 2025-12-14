"""
DeepSeek Provider
"""
from typing import AsyncGenerator
import httpx

from app.services.translation.providers.base import TranslationProvider


class DeepSeekProvider(TranslationProvider):
    """DeepSeek 翻译"""
    
    API_BASE = "https://api.deepseek.com/v1"
    MODEL = "deepseek-chat"
    
    async def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> str:
        """Translate using DeepSeek"""
        prompt = self.get_prompt(text, source_lang, target_lang)
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.API_BASE}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.MODEL,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.3,
                },
                timeout=60
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
    
    async def translate_stream(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> AsyncGenerator[str, None]:
        """Stream translate using DeepSeek"""
        prompt = self.get_prompt(text, source_lang, target_lang)
        
        async with httpx.AsyncClient() as client:
            async with client.stream(
                "POST",
                f"{self.API_BASE}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.MODEL,
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.3,
                    "stream": True
                },
                timeout=60
            ) as response:
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            break
                        import json
                        chunk = json.loads(data)
                        if "choices" in chunk and chunk["choices"]:
                            delta = chunk["choices"][0].get("delta", {})
                            if "content" in delta:
                                yield delta["content"]
