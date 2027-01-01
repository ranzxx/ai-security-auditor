import httpx

from backend.config import settings
from backend.schemas import AuditError, AuditResponse

SYSTEM_PROMPTS = f"AI berperan sebagai Application Security Engineer yang mengacu pada pola celah umum (seperti OWASP API Security Top 10: BOLA, broken auth, hardcoded secrets, injection, missing rate limiting) dan wajib membalas hanya dalam format JSON murni sesuai struktur {AuditResponse.model_json_schema()}. Jangan bungkus JSON dengan markdown code block (json). Balas langsung JSON murni."

def parse_audit(raw: str) -> AuditResponse:
    text = raw.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0]
    return AuditResponse.model_validate_json(text)

async def audit_code(content: str) -> AuditResponse:
    try:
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
    
        return parse_audit(response.json()['choices'][0]['message']['content'])
    except httpx.HTTPError as e:
        raise AuditError("Gagal menghubungi layanan AI") from e
    except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
        raise AuditError("Respons AI tidak valid") from e