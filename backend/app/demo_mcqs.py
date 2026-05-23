"""Curated demo MCQs used when ANTHROPIC_API_KEY is unset.

Lets the project demo end-to-end without a paid key. The frontend surfaces
a banner when `demo_mode` is true in the response so the user knows what
they're seeing isn't from the live LLM.
"""
from .models import MCQ, Difficulty, BloomLevel


_POOL: list[dict] = [
    {
        "question": "In C3 photosynthesis, what is the primary CO2-fixing enzyme?",
        "options": ["RuBisCO", "PEP carboxylase", "ATP synthase", "Pyruvate kinase"],
        "correct_index": 0,
        "explanation": "C3 plants fix CO2 directly via RuBisCO into a 3-carbon intermediate (3-PGA). PEP carboxylase is the initial fixer in C4 plants instead.",
        "bloom_level": "remember",
    },
    {
        "question": "Why are C4 plants more efficient than C3 plants in hot, dry environments?",
        "options": [
            "They open their stomata wider during the day",
            "They concentrate CO2 near RuBisCO, reducing photorespiration",
            "They use ATP synthase only at night",
            "They lack chloroplasts entirely",
        ],
        "correct_index": 1,
        "explanation": "C4 plants spatially separate CO2 fixation (mesophyll) from the Calvin cycle (bundle-sheath), concentrating CO2 near RuBisCO so it does less wasteful O2 binding (photorespiration) in heat.",
        "bloom_level": "understand",
    },
    {
        "question": "A botanist observes that a tropical grass thrives in 38°C drought conditions while a temperate wheat variety wilts. Which pathway most likely explains the grass's advantage?",
        "options": ["C3", "C4", "CAM-only", "Anaerobic respiration"],
        "correct_index": 1,
        "explanation": "C4 pathway (Hatch-Slack) is concentrated in tropical grasses (maize, sugarcane, sorghum) and is the canonical adaptation to hot/dry conditions because it suppresses photorespiration.",
        "bloom_level": "apply",
    },
    {
        "question": "Which of the following is NOT a hallmark of CAM photosynthesis?",
        "options": [
            "Stomata open at night",
            "CO2 stored as malate",
            "Active during the day in bundle-sheath cells only",
            "Common in succulents like cactus and pineapple",
        ],
        "correct_index": 2,
        "explanation": "CAM separates CO2 uptake (night) from the Calvin cycle (day) in time, not in space. The bundle-sheath spatial separation is the C4 strategy. The other three options are true of CAM.",
        "bloom_level": "analyze",
    },
    {
        "question": "If a global temperature increase of 4°C wiped out half of C3 crop yields, which strategy would most plausibly maintain food security?",
        "options": [
            "Banning the use of fertilizers",
            "Engineering C4 traits into C3 staples like rice",
            "Switching all agriculture to CAM species",
            "Removing all carbon dioxide from the atmosphere",
        ],
        "correct_index": 1,
        "explanation": "Active research (e.g. the C4 Rice Project) targets installing C4 traits into rice precisely because it would mitigate photorespiration losses under heat stress. CAM is unsuited to staple grains; the other options are infeasible.",
        "bloom_level": "evaluate",
    },
    {
        "question": "What does the second law of thermodynamics state about isolated systems?",
        "options": [
            "Energy is always conserved",
            "Entropy always decreases",
            "Entropy tends to increase over time",
            "Temperature is always constant",
        ],
        "correct_index": 2,
        "explanation": "The second law states that the total entropy of an isolated system can never decrease over time — it increases or, at best, stays constant in reversible processes.",
        "bloom_level": "remember",
    },
    {
        "question": "Why is Big O notation considered an asymptotic upper bound?",
        "options": [
            "It describes best-case running time",
            "It expresses behavior as input size grows toward infinity, ignoring constants",
            "It is only valid for sorted inputs",
            "It measures actual wall-clock time in seconds",
        ],
        "correct_index": 1,
        "explanation": "Big O characterizes how an algorithm's resource usage grows as n → ∞, dropping lower-order terms and constant factors. It is an upper bound on the growth rate, not a guarantee of exact runtime.",
        "bloom_level": "understand",
    },
    {
        "question": "Which data structure provides O(1) average-case lookup, insertion, and deletion?",
        "options": ["Sorted array", "Singly linked list", "Hash table", "Binary search tree"],
        "correct_index": 2,
        "explanation": "Hash tables achieve O(1) average-case for the three operations via direct addressing; worst case degrades to O(n) under heavy collisions or adversarial inputs.",
        "bloom_level": "apply",
    },
    {
        "question": "When designing a caching layer that must serve 100k requests/sec, which trade-off is most relevant?",
        "options": [
            "Pretty-printed JSON over compact JSON",
            "Strong consistency over availability under partition",
            "Verbose logging in the hot path",
            "Synchronous DNS lookups per request",
        ],
        "correct_index": 1,
        "explanation": "At that throughput, the CAP-theorem trade-off (strong consistency vs availability under network partition) directly shapes architecture. The other options are obvious anti-patterns, not trade-offs.",
        "bloom_level": "evaluate",
    },
    {
        "question": "Which of the following is most likely to indicate a memory leak in a long-running service?",
        "options": [
            "CPU spikes that subside between requests",
            "Steady increase in resident set size (RSS) over hours, no decrease after GC",
            "Occasional 502s during deploys",
            "Disk I/O bursts during scheduled jobs",
        ],
        "correct_index": 1,
        "explanation": "Monotonic RSS growth that survives GC is the canonical fingerprint of a leak (e.g. live references retained in a long-lived cache). The other symptoms have unrelated common causes.",
        "bloom_level": "analyze",
    },
]


def demo_mcqs(count: int, difficulty: Difficulty, bloom_level: BloomLevel) -> list[MCQ]:
    out: list[MCQ] = []
    for i in range(count):
        base = _POOL[i % len(_POOL)]
        out.append(
            MCQ(
                question=base["question"],
                options=base["options"],
                correct_index=base["correct_index"],
                explanation=base["explanation"],
                difficulty=difficulty,
                bloom_level=bloom_level,
                source_excerpt="[demo mode — set ANTHROPIC_API_KEY for real generation grounded in your source]",
            )
        )
    return out
