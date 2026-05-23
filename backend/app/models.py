from typing import Literal
from pydantic import BaseModel, Field


Difficulty = Literal["easy", "medium", "hard"]
BloomLevel = Literal["remember", "understand", "apply", "analyze", "evaluate", "create"]


class MCQ(BaseModel):
    question: str
    options: list[str] = Field(min_length=4, max_length=4)
    correct_index: int = Field(ge=0, le=3)
    explanation: str
    difficulty: Difficulty
    bloom_level: BloomLevel
    source_excerpt: str | None = None


class GenerateRequest(BaseModel):
    topic: str | None = None
    count: int = Field(default=10, ge=1, le=50)
    difficulty: Difficulty = "medium"
    bloom_level: BloomLevel = "understand"


class GenerateResponse(BaseModel):
    mcqs: list[MCQ]
    count: int
    demo_mode: bool = False


class User(BaseModel):
    id: int
    email: str
    role: Literal["teacher", "admin"] = "teacher"
