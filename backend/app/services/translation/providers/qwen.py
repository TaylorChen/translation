"""
通义千问 Qwen Provider
"""
from typing import AsyncGenerator
import httpx

from app.services.translation.providers.base import TranslationProvider


class QwenProvider(TranslationProvider):
    """通义千问翻译"""
    
    API_BASE = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
    MODEL = "qwen-max"
    
    async def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> str:
        """Translate using 通义千问"""
        prompt = self.get_prompt(text, source_lang, target_lang)
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.API_BASE,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.MODEL,
                    "input": {
                        "messages": [{"role": "user", "content": prompt}]
                    },
                    "parameters": {
                        "temperature": 0.3,
                    }
                },
                timeout=60
            )
            response.raise_for_status()
            data = response.json()
            return data["output"]["text"]
    
    async def translate_stream(
        self,
        text: str,
        source_lang: str,
        target_lang: str
    ) -> AsyncGenerator[str, None]:
        """Stream translate using 通义千问"""
        prompt = self.get_prompt(text, source_lang, target_lang)
        
        async with httpx.AsyncClient() as client:
            async with client.stream(
                "POST",
                self.API_BASE,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "X-DashScope-SSE": "enable"
                },
                json={
                    "model": self.MODEL,
                    "input": {
                        "messages": [{"role": "user", "content": prompt}]
                    },
                    "parameters": {
                        "temperature": 0.3,
                        "incremental_output": True
                    }
                },
                timeout=60
            ) as response:
                async for line in response.aiter_lines():
                    if line.startswith("data:"):
                        import json
                        data = json.loads(line[5:])
                        if "output" in data and "text" in data["output"]:
                            yield data["output"]["text"]
