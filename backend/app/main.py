from fastapi import FastAPI, UploadFile, File, Form, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Literal

from .models import GenerateRequest, GenerateResponse, MCQ
from .llm import generate_mcqs, DEMO_MODE
from .pdf_parser import extract_text
from .auth import require_user

app = FastAPI(title="AI Quiz Generator", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)


@app.get("/health")
def health() -> dict[str, object]:
    return {"status": "ok", "demo_mode": DEMO_MODE}


@app.post("/generate", response_model=GenerateResponse)
async def generate(
    pdf: UploadFile | None = File(None),
    topic: str | None = Form(None),
    count: int = Form(10),
    difficulty: Literal["easy", "medium", "hard"] = Form("medium"),
    bloom_level: Literal["remember", "understand", "apply", "analyze", "evaluate", "create"] = Form("understand"),
    user=Depends(require_user),
) -> GenerateResponse:
    if not pdf and not topic:
        raise HTTPException(status_code=400, detail="Provide either a PDF or a topic prompt.")

    source_text = ""
    if pdf:
        source_text = await extract_text(pdf)
    if topic:
        source_text += f"\n\n[TOPIC PROMPT]\n{topic}"

    mcqs = await generate_mcqs(
        source_text=source_text,
        count=count,
        difficulty=difficulty,
        bloom_level=bloom_level,
    )
    return GenerateResponse(mcqs=mcqs, count=len(mcqs), demo_mode=DEMO_MODE)
