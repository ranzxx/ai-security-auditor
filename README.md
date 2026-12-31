# AI Security Auditor

A full-stack web application that analyzes API endpoints and code snippets for common security vulnerabilities (inspired by the OWASP API Security Top 10) using a **Next.js** frontend and a **FastAPI** AI backend.

## Screenshots

### Landing Page (Code Input)
![AI Security Auditor Landing Page](docs/landing-page.png)

### Audit Results
![AI Security Auditor Results](docs/audit-results.png)

## Architecture

```text
Next.js (Frontend) ──POST /api/audit──> FastAPI (Backend) ──> OpenRouter LLM (+ Fallbacks)
       ^                                       │
       └────────── Validated JSON ─────────────┘
                  (Pydantic Schema)
```

## Features

- **Structured Security Analysis:** Detects vulnerabilities such as SQL injection, hardcoded secrets, broken object-level authorization (BOLA), sensitive data exposure, and missing rate limiting.
- **Model Fallbacks:** Supports automatic OpenRouter fallback models via environment configuration to improve reliability.
- **Severity Classification:** Categorizes findings into `high`, `medium`, `low`, and `info` with clear descriptions and remediation steps.
- **Type-Safe Contract:** Enforces matching request/response schemas across Python (`Pydantic`) and TypeScript.
- **Minimalist UI:** Clean monochrome interface built with Tailwind CSS and `shadcn/ui`.
- **Unit Tested Backend:** FastAPI endpoints and schema validation tested offline using `pytest` and `AsyncMock`.

## Limitations

- **LLM-assisted, not a replacement for manual review:** This tool uses an LLM to suggest potential security issues based on the provided snippet. Findings are not guaranteed to be complete or accurate and always require human verification.
- **False positives & false negatives:** The model may flag safe code as risky or miss real vulnerabilities, especially when issues span multiple files or depend on runtime configuration.
- **Context limit:** Analysis is limited to single pasted snippets (`max_length` enforced by the API) and does not inspect the full repository, dependencies, or deployment environment.
- **Rate limiting:** The public API endpoint is rate-limited (`10/minute` per IP) using `slowapi` (in-memory storage, suitable for single-instance demos).

## Tech Stack

- **Frontend:** Next.js (App Router), TypeScript, Tailwind CSS, shadcn/ui
- **Backend:** Python, `uv`, FastAPI, `httpx` (async), `pydantic-settings`, `pytest`
- **AI Provider:** OpenRouter API

## Project Structure

```text
ai-security-auditor/
├── backend/
│   ├── src/backend/
│   │   ├── config.py     # Pydantic settings & .env loader
│   │   ├── schemas.py    # AuditRequest, Finding, AuditResponse models
│   │   ├── auditor.py    # Async OpenRouter client & JSON validation
│   │   └── main.py       # FastAPI app, CORS, /health, /api/audit
│   ├── tests/
│   │   └── test_api.py   # Offline endpoint & schema unit tests
│   ├── .env.example
│   └── pyproject.toml
├── frontend/
│   ├── app/
│   │   ├── components/
│   │   │   ├── AuditForm.tsx
│   │   │   └── AuditResults.tsx
│   │   └── page.tsx
│   ├── types/
│   │   └── audit.ts      # TypeScript interfaces matching backend schemas
│   ├── .env.example
│   └── package.json
├── docs/
│   ├── landing-page.png
│   └── audit-results.png
└── README.md
```

## Setup & Installation

### 1. Clone the repository

```bash
git clone [https://github.com/ranzxx/ai-security-auditor.git](https://github.com/ranzxx/ai-security-auditor.git)
cd ai-security-auditor
```

### 2. Run the Backend (FastAPI)

```bash
cd backend
uv sync
```

Copy `.env.example` to `.env` and fill in your values (`OPENROUTER_API_KEY`, `OPENROUTER_MODEL`, optional `OPENROUTER_FALLBACK_MODELS`, and `FRONTEND_URL`):

```bash
# macOS / Linux / Git Bash
cp .env.example .env

# Windows (Command Prompt / PowerShell)
copy .env.example .env
```

Start the backend server:

```bash
uv run fastapi dev src/backend/main.py
```

The API will be available at `http://127.0.0.1:8000` (Swagger docs at `/docs`).

### 3. Run the Frontend (Next.js)

Open a new terminal:

```bash
cd frontend
npm install
```

Copy `.env.example` to `.env.local` and set `NEXT_PUBLIC_API_URL=http://localhost:8000`:

```bash
# macOS / Linux / Git Bash
cp .env.example .env.local

# Windows (Command Prompt / PowerShell)
copy .env.example .env.local
```

Start the frontend dev server:

```bash
npm run dev
```

Open `http://localhost:3000` in your browser.

## Running Tests

```bash
cd backend
uv run pytest
```

## License

MIT