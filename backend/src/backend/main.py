import json

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from backend.auditor import audit_code
from backend.config import settings
from backend.schemas import AuditError, AuditRequest, AuditResponse

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title="AI Security Auditor API")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

@app.exception_handler(AuditError)
async def audit_error_handler(request, exc: AuditError):
    return JSONResponse(status_code=502, content={"detail": str(exc)})

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/api/audit", response_model=AuditResponse)
@limiter.limit("10/minute")
async def audit_endpoint(request: Request, body: AuditRequest):
    try:
        return await audit_code(body.code)
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="The AI provider timed out. Please try again.",
        )
    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="Failed to communicate with the AI provider.",
        )
    except (json.JSONDecodeError, ValidationError):
        raise HTTPException(
            status_code=502,
            detail="AI provider returned an invalid response format.",
        )