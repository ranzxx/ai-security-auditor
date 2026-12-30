import json

import httpx

from backend.config import settings
from backend.schemas import AuditResponse

SYSTEM_PROMPTS = f"AI berperan sebagai Application Security Engineer yang mengacu pada pola celah umum (seperti OWASP API Security Top 10: BOLA, broken auth, hardcoded secrets, injection, missing rate limiting) dan wajib membalas hanya dalam format JSON murni sesuai struktur {AuditResponse.model_json_schema()}. Jangan bungkus JSON dengan markdown code block (json). Balas langsung JSON murni."

async def audit_code(content: str) -> AuditResponse:
    async with httpx.AsyncClient() as client:
        response = await client.post(
            url = "https://openrouter.ai/api/v1/chat/completions",
            headers = {
                "Authorization": f"Bearer {settings.openrouter_api_key}",
                "Content-Type": "application/json",
            },
            json = {
                "model": settings.openrouter_model,
                "messages": [
                    {
                        "role": 'system',
                        "content": SYSTEM_PROMPTS
                    },
                    {
                        "role": "user",
                        "content": content
                    }
                ]
            },
            timeout=60.0
        )

        response.raise_for_status()
        response = response.json()
        raw_content = response['choices'][0]['message']['content']
        parsed_data = json.loads(raw_content)
        return AuditResponse.model_validate(parsed_data)
