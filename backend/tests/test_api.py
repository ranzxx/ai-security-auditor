from unittest.mock import AsyncMock, patch

import pytest
from backend.main import app
from backend.schemas import AuditResponse, Finding
from fastapi.testclient import TestClient
from pydantic import ValidationError

client = TestClient(app)

def test_health_check():
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_audit_response_invalid_severity():
    invalid_data = {
        "summary": "Test summary",
        "findings": [
            {
                "severity": "critical",
                "title": "SQL Injection",
                "line": 10,
                "description": "Query string interpolation",
                "recommendation": "Use parameterized query",
            }
        ],
    }
    with pytest.raises(ValidationError):
        AuditResponse.model_validate(invalid_data)


def test_audit_endpoint_mocked():
    mock_result = AuditResponse(
        summary="Found hardcoded secret.",
        findings=[
            Finding(
                severity="high",
                title="Hardcoded API Key",
                line=2,
                description="Secret key is exposed in source code.",
                recommendation="Move it to environment variables.",
            )
        ],
    )


    with patch("backend.main.audit_code", new=AsyncMock(return_value=mock_result)):
        response = client.post(
            "/api/audit",
            json={"code": "API_KEY = 'sk-123'", "language": "python"},
        )

    assert response.status_code == 200
    data = response.json()
    assert data["summary"] == "Found hardcoded secret."
    assert len(data["findings"]) == 1
    assert data["findings"][0]["severity"] == "high"