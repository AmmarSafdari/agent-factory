# Agent Factory — Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERFACES                             │
│                                                                     │
│  ┌──────────────────────┐          ┌──────────────────────┐        │
│  │   Next.js Web App    │          │   ChatGPT Custom GPT │        │
│  │   localhost:3000      │          │   (Actions via YAML) │        │
│  │                      │          │                      │        │
│  │  / ─── Landing       │          │  concept-explainer   │        │
│  │  /modules ─── Browse │          │  quiz-master         │        │
│  │  /dashboard ── Stats │          │  socratic-tutor      │        │
│  │  /premium ─── AI     │          │  progress-motivator  │        │
│  └──────────┬───────────┘          └──────────┬───────────┘        │
│             │                                  │                    │
│             │          HTTP / JSON              │                   │
│             └──────────────┬───────────────────┘                   │
└────────────────────────────┼────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     FastAPI BACKEND (port 8001)                     │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │              PHASE 1 — DETERMINISTIC (Zero LLM)             │   │
│  │                                                             │   │
│  │  /content/modules ─────────── List modules (meta.json)      │   │
│  │  /content/{mod}/{lesson} ──── Serve markdown                │   │
│  │  /quiz/{lesson} ──────────── Serve questions (JSON)         │   │
│  │  /quiz/{lesson}/submit ───── Grade via answer key           │   │
│  │  /progress ───────────────── Read progress (SQLite)         │   │
│  │  /progress/{lesson} ─────── Write progress (SQLite)         │   │
│  │  /dashboard ──────────────── Aggregate stats                │   │
│  │                                                             │   │
│  │  Cost: $0.00 per request    No API keys needed              │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │              PHASE 2 — HYBRID INTELLIGENCE (Gated)          │   │
│  │                                                             │   │
│  │  /premium/adaptive-path ──── LLM learning path  ($0.018)   │   │
│  │  /premium/assessment ─────── LLM grade answer   ($0.014)   │   │
│  │  /premium/usage ──────────── Cost tracking       ($0.00)    │   │
│  │                                                             │   │
│  │  Cost: $0.014–$0.090/req    Requires OPENAI_API_KEY         │   │
│  └──────────────┬──────────────────────────────────────────────┘   │
│                 │                                                    │
└─────────────────┼────────────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        EXTERNAL SERVICES                            │
│                                                                     │
│  ┌──────────────────┐          ┌──────────────────────┐            │
│  │    SQLite DB      │          │   Claude Sonnet API  │            │
│  │                  │          │   (OpenAI-compatible) │            │
│  │  progress table  │          │                      │            │
│  │  llm_usage table │          │  gpt-4o-mini model   │            │
│  └──────────────────┘          └──────────────────────┘            │
│                                                                     │
│  ┌──────────────────┐                                              │
│  │   Static Files    │                                              │
│  │                  │                                              │
│  │  content/*.md    │                                              │
│  │  quizzes/*.json  │                                              │
│  │  skills/*.md     │                                              │
│  └──────────────────┘                                              │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow

```
Student reads lesson:
  Web/ChatGPT → GET /content/{mod}/{lesson} → Read .md file → Return markdown

Student takes quiz:
  Web/ChatGPT → GET /quiz/{lesson} → Read .json → Return questions
  Web/ChatGPT → POST /quiz/{lesson}/submit → Compare answer key → Return score
  Web/ChatGPT → POST /progress/{lesson} → Write SQLite → Return entry

Student requests AI path (Premium):
  Web → POST /premium/adaptive-path
      → Read all modules + user progress
      → Build prompt → Call Claude Sonnet → Parse JSON
      → Log to llm_usage table → Return path

Student submits free-text answer (Premium):
  Web → POST /premium/assessment
      → Load lesson markdown as context
      → Build prompt → Call Claude Sonnet → Parse grade/feedback
      → Log to llm_usage table → Return result
```

## Tier Gating

```
                    Free    Premium   Pro     Team
                    ─────   ───────   ─────   ─────
Phase 1 APIs        ◉ *     ◉        ◉       ◉
Premium APIs        ✗       ✗        ◉       ◉
Team Analytics      ✗       ✗        ✗       ◉
Seats               1       1        1       5

* Free tier: first 3 chapters only
```

Export this diagram as PNG/PDF by rendering in any markdown viewer or converting via `mermaid`, `asciiflow`, or screenshot.
