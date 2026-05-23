"""LLM-backed MCQ generation with chain-of-thought + self-verification.

Two-pass design:
  1. draft pass — Claude produces N MCQs grounded in the source, with hidden reasoning.
  2. verify pass — Claude critiques each draft for factuality, single-correct-answer, and Bloom's-level match.

Source chunks are sent with prompt caching so repeated generations on the same PDF are cheap and fast.
"""
import json
import os
from anthropic import AsyncAnthropic

from .models import MCQ, Difficulty, BloomLevel
from .demo_mcqs import demo_mcqs

_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "").strip()
_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6")

# Treat empty key, the .env.example placeholder, or anything that doesn't look
# like a real key as "no key" so the project demos end-to-end without one.
DEMO_MODE = not _API_KEY or _API_KEY.startswith("sk-ant-...") or len(_API_KEY) < 20

_client = AsyncAnthropic(api_key=_API_KEY) if not DEMO_MODE else None

DRAFT_SYSTEM = """You are an expert assessment writer. Generate multiple-choice questions grounded strictly in the supplied source text.

Rules:
- Exactly 4 options per question, labeled 0..3
- Exactly one correct answer
- The correct option must be unambiguously supported by the source
- Distractors must be plausible but clearly wrong on close reading
- Difficulty and Bloom's-taxonomy level must match what was requested
- Include a short explanation citing the supporting excerpt

Reason about your draft in <thinking> tags, then output only a JSON array of MCQs.
"""

VERIFY_SYSTEM = """You are a strict assessment reviewer. For each MCQ, check:
1. Is the correct answer unambiguously supported by the source?
2. Is there exactly one correct option?
3. Does the difficulty and Bloom's level match the request?

Output a JSON array of {keep: bool, mcq: <possibly-corrected MCQ>, notes: str}.
"""


async def generate_mcqs(
    source_text: str,
    count: int,
    difficulty: Difficulty,
    bloom_level: BloomLevel,
) -> list[MCQ]:
    """Draft + verify pipeline. Returns only MCQs that survived verification."""
    if DEMO_MODE:
        return demo_mcqs(count, difficulty, bloom_level)
    draft = await _draft_pass(source_text, count, difficulty, bloom_level)
    verified = await _verify_pass(source_text, draft)
    return verified


async def _draft_pass(source: str, count: int, difficulty: Difficulty, bloom: BloomLevel) -> list[MCQ]:
    user_msg = (
        f"Generate {count} MCQs at difficulty='{difficulty}' and bloom_level='{bloom}'.\n"
        f"Output a JSON array conforming to:\n"
        f'{{"question": str, "options": [str, str, str, str], "correct_index": int, '
        f'"explanation": str, "difficulty": str, "bloom_level": str, "source_excerpt": str}}'
    )
    resp = await _client.messages.create(
        model=_MODEL,
        max_tokens=8000,
        system=DRAFT_SYSTEM,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": f"<source>\n{source}\n</source>",
                        "cache_control": {"type": "ephemeral"},
                    },
                    {"type": "text", "text": user_msg},
                ],
            }
        ],
    )
    return _parse_mcqs(resp.content[0].text)


async def _verify_pass(source: str, draft: list[MCQ]) -> list[MCQ]:
    draft_json = json.dumps([m.model_dump() for m in draft])
    resp = await _client.messages.create(
        model=_MODEL,
        max_tokens=8000,
        system=VERIFY_SYSTEM,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": f"<source>\n{source}\n</source>",
                        "cache_control": {"type": "ephemeral"},
                    },
                    {"type": "text", "text": f"<draft>\n{draft_json}\n</draft>"},
                ],
            }
        ],
    )
    verdicts = json.loads(_strip_to_json(resp.content[0].text))
    return [MCQ(**v["mcq"]) for v in verdicts if v.get("keep")]


def _parse_mcqs(raw: str) -> list[MCQ]:
    return [MCQ(**item) for item in json.loads(_strip_to_json(raw))]


def _strip_to_json(text: str) -> str:
    """Find the outermost JSON array in a model reply."""
    start = text.find("[")
    end = text.rfind("]")
    if start == -1 or end == -1:
        raise ValueError(f"No JSON array found in model reply: {text[:200]}")
    return text[start : end + 1]
