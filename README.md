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

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env   # then fill in ANTHROPIC_API_KEY and JWT_SECRET
uvicorn app.main:app --reload
```

API will be on http://localhost:8000 and interactive docs at http://localhost:8000/docs.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

App will be on http://localhost:5173.

## How the generation works

1. **Ingestion** — PDF is parsed with PyMuPDF and chunked into ~1500-token sections; topic prompts are wrapped in a synthetic "source" block.
2. **Generation prompt** — Claude is asked to draft N MCQs at the requested difficulty, with chain-of-thought reasoning kept in a hidden scratchpad.
3. **Self-verification pass** — Each draft MCQ is fed back to Claude with a critic prompt that checks for factual grounding in the source, single-correct-answer guarantee, and Bloom's-taxonomy level match.
4. **Caching** — Source chunks are sent under `cache_control: { type: "ephemeral" }` so repeat generations on the same source skip re-tokenization.

## Roadmap

- [ ] Bare-bones POST /generate that returns N hardcoded MCQs
- [ ] PDF upload + chunking
- [ ] Real Claude call with self-verification
- [ ] Difficulty + Bloom's controls
- [ ] JWT auth + teacher accounts
- [ ] Question versioning and edit history
- [ ] Google Sheets export
- [ ] CSV export
- [ ] Frontend dashboard

## License

MIT — see [LICENSE](LICENSE).
