# Agent Factory — Architecture Pattern

```
ChatGPT App (Custom GPT / Actions)
 ↓
FastAPI Backend (localhost:8000)
 ├─ Deterministic APIs (Phase 1) ── zero LLM, zero cost
 │   ├─ GET  /content/modules
 │   ├─ GET  /content/{module}/{lesson}
 │   ├─ GET  /quiz/{lesson}
 │   ├─ POST /quiz/{lesson}/submit
 │   ├─ GET  /progress
 │   ├─ POST /progress/{lesson}
 │   └─ GET  /dashboard
 │
 └─ Hybrid Intelligence APIs (Phase 2) ── gated, LLM-backed
     ├─ POST /premium/adaptive-path
     ├─ POST /premium/assessment
     └─ GET  /premium/usage
```

## Zero-LLM Features (Phase 1)

| Route | What it does | Why zero-LLM |
|-------|-------------|--------------|
| `/content/*` | Serve course modules and lesson markdown | Static content — no intelligence needed |
| `/quiz/{lesson}` | Serve multiple-choice questions | Questions are pre-authored in JSON |
| `/quiz/{lesson}/submit` | Grade quiz, return score + details | Answer key comparison is deterministic |
| `/progress/*` | Read/write per-user lesson completion | Simple CRUD on SQLite |
| `/dashboard` | Render progress summary | Aggregation query, no reasoning required |

**Key insight:** Every core tutoring operation — content delivery, quiz grading, progress tracking — is deterministic. This means:
- **$0.00 cost** for the entire learning workflow
- **No API key required** to run Phase 1
- **Infinite scalability** — no rate limits, no token budgets
- **Fully testable** — no stochastic outputs

## Hybrid Features (Phase 2)

| Route | What it does | Why LLM is necessary |
|-------|-------------|---------------------|
| `/premium/adaptive-path` | Personalized lesson ordering with reasons | Requires reasoning over user progress + module dependencies to produce a justified sequence. Rule-based ordering can't explain *why*. |
| `/premium/assessment` | Grade free-text answers 0-100 + feedback | Open-ended student responses can't be graded with string matching or regex. Semantic understanding is required. |
| `/premium/usage` | Token/cost breakdown per user | Deterministic (reads `llm_usage` table) — but lives under `/premium` because it only matters if LLM features are used. |

### Why hybrid was necessary

1. **Adaptive pathing** — A static lesson order works for most students, but struggling or advanced learners need reordering. A rule engine would require hand-coded heuristics for every module combination. The LLM generalizes across any course structure.

2. **Free-text grading** — Multiple-choice quizzes (Phase 1) test recognition. Free-text assessment tests understanding. There is no deterministic algorithm that can grade "Explain how a ReAct agent works" — this fundamentally requires language understanding.

## Cost Per User

| Model | Input rate | Output rate |
|-------|-----------|-------------|
| gpt-4.1-nano | $0.10 / 1M tokens | $0.40 / 1M tokens |

### Estimated usage per session

| Action | Input tokens | Output tokens | Cost |
|--------|-------------|--------------|------|
| 1 adaptive-path call | ~1,500 | ~500 | $0.000525 |
| 1 assessment call | ~800 | ~200 | $0.000240 |
| **Typical session (1 path + 3 assessments)** | **~3,900** | **~1,100** | **$0.001245** |

**Bottom line: ~$0.001 per student session.** A 1,000-student cohort costs ~$1.25 total for premium features, while all core tutoring remains free.

## Gating Strategy

- All LLM routes are isolated under `/premium/*`
- The `llm_usage` table logs every call with token counts and cost
- Usage endpoint lets admins monitor spend in real-time
- No LLM dependency leaks into Phase 1 — if `OPENAI_API_KEY` is unset, Phase 1 runs perfectly

## Architecture Decisions

| Decision | Rationale |
|----------|-----------|
| Separate `/premium` router | Clear cost boundary; Phase 1 never touches OpenAI |
| SQLite `llm_usage` table | Per-request cost tracking without external monitoring |
| `gpt-4.1-nano` model | Cheapest capable model; assessment and pathing don't need larger models |
| Async OpenAI client | Non-blocking; FastAPI can serve deterministic routes while LLM calls are in-flight |
| Cost calculated at call time | No delayed billing surprises; usage endpoint is always accurate |
