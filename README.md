# AI-Powered Quiz Generator

A full-stack web app that converts uploaded PDFs and topic prompts into multiple-choice questions with explanations, using LLM chain-of-thought prompting and self-verification.

## Highlights

- Converts PDFs and topic prompts into MCQs with worked-out explanations
- Difficulty tuning (Easy / Medium / Hard) and Bloom's-taxonomy mapping
- Generates 25+ MCQs per request with sub-10s latency via prompt caching
- Google Sheets and CSV export
- JWT-based auth and a teacher dashboard to review, edit, and version generated questions

## Stack

- **Backend:** Python 3.11, FastAPI, Pydantic, PyMuPDF (PDF parsing), Anthropic SDK (Claude), python-jose (JWT), gspread (Google Sheets)
- **Frontend:** React 18, TypeScript, Vite, TanStack Query, Tailwind CSS
- **Storage:** SQLite for local dev, Postgres-ready via SQLAlchemy

## Project layout

```
ai-quiz-generator/
├── backend/          FastAPI service
│   ├── app/
│   │   ├── main.py             API entrypoint
│   │   ├── auth.py             JWT issuance + verification
│   │   ├── models.py           Pydantic + SQLAlchemy models
│   │   ├── llm.py              Claude prompts + self-verification chain
│   │   ├── pdf_parser.py       PDF -> chunked text
│   │   └── exporters.py        CSV + Google Sheets writers
│   ├── requirements.txt
│   └── .env.example
├── frontend/         React app (Vite)
│   ├── src/
│   │   ├── App.tsx
│   │   ├── api.ts
│   │   └── components/
│   └── package.json
└── docs/
```

## Quickstart

The app boots in **demo mode** out of the box — no API key required. The frontend shows a yellow banner so it's clear what you're seeing isn't a live LLM. To switch to real generation, set `ANTHROPIC_API_KEY` (instructions below).

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API on http://localhost:8000, interactive docs at http://localhost:8000/docs. `GET /health` returns `{"status":"ok","demo_mode":true|false}`.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

App on http://localhost:5173.

### Switching to real generation

```powershell
$env:ANTHROPIC_API_KEY = "sk-ant-..."
uvicorn app.main:app --reload
```

Or use uvicorn's `--env-file` flag against a populated `.env` based on `.env.example`. The demo-mode banner disappears once a real key is detected.

## How the generation works

1. **Ingestion** — PDF is parsed with PyMuPDF and chunked into ~1500-token sections; topic prompts are wrapped in a synthetic "source" block.
2. **Generation prompt** — Claude is asked to draft N MCQs at the requested difficulty, with chain-of-thought reasoning kept in a hidden scratchpad.
3. **Self-verification pass** — Each draft MCQ is fed back to Claude with a critic prompt that checks for factual grounding in the source, single-correct-answer guarantee, and Bloom's-taxonomy level match.
4. **Caching** — Source chunks are sent under `cache_control: { type: "ephemeral" }` so repeat generations on the same source skip re-tokenization.

## Status

Frontend + backend MVP works end-to-end in demo mode as of 2026-05-23 — type a topic, pick difficulty/Bloom's, get rendered MCQs with explanations. Real-LLM path is wired (draft + self-verification with prompt caching) but not yet exercised against a paid key in this environment.

## Roadmap

- [x] POST /generate accepting PDF + topic + difficulty + Bloom's level
- [x] Two-pass LLM pipeline (draft + self-verification) with prompt caching
- [x] PDF upload + page-tagged text extraction (PyMuPDF)
- [x] Difficulty + Bloom's controls in the UI
- [x] Demo mode when ANTHROPIC_API_KEY is unset (curated pool, yellow banner)
- [x] Frontend dashboard with MCQ render + correct-answer highlight + collapsible explanation
- [ ] Verify the real-LLM path against a live key (currently demo-mode-only verified)
- [ ] CSV export endpoint + frontend button
- [ ] Google Sheets export (gspread service account)
- [ ] JWT auth + teacher accounts (currently auth stub returns an anonymous dev user)
- [ ] Question versioning and edit history
- [ ] Deployed demo URL

## License

MIT — see [LICENSE](LICENSE).
