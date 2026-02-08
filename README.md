# Agent Factory

A zero-backend-LLM course platform for AI agent education. Deterministic core with optional hybrid intelligence features.

## Architecture

```
Next.js Web App (localhost:3000)
        ↓
FastAPI Backend (localhost:8001)
 ├─ Phase 1: Deterministic APIs     ← zero LLM, zero cost
 │   ├─ Content delivery (markdown)
 │   ├─ Quiz grading (answer-key)
 │   ├─ Progress tracking (SQLite)
 │   └─ Dashboard (aggregation)
 └─ Phase 2: Hybrid APIs            ← GPT-4.1-nano, gated
     ├─ Adaptive learning path
     ├─ LLM-graded assessments
     └─ Token/cost tracking
```

## Quick Start

### Backend
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```
API docs at http://localhost:8001/docs

### Frontend
```bash
cd web
npm install
npm run dev
```
App at http://localhost:3000

### Environment
```bash
# Required only for premium features
export OPENAI_API_KEY=your_key_here
```

## Project Structure

```
agent-factory/
├── app/                    # FastAPI backend
│   ├── main.py             # App entrypoint + router mounting
│   ├── db.py               # SQLite (progress + llm_usage tables)
│   ├── models.py           # Pydantic request/response schemas
│   ├── llm.py              # Async OpenAI wrapper + cost tracking
│   └── routers/
│       ├── content.py      # GET /content/modules, /content/{mod}/{lesson}
│       ├── quiz.py         # GET /quiz/{lesson}, POST /quiz/{lesson}/submit
│       ├── progress.py     # GET /progress, POST /progress/{lesson}
│       ├── dashboard.py    # GET /dashboard
│       └── premium.py      # POST /premium/adaptive-path, /assessment, GET /usage
├── content/                # Course markdown + module metadata
├── quizzes/                # Quiz JSON files
├── skills/                 # ChatGPT Action skill prompts (.skill.md)
├── specs/                  # Architecture, cost analysis, specifications
├── web/                    # Next.js frontend
│   └── src/
│       ├── lib/api.ts      # Typed API client
│       └── app/            # Pages: /, /modules, /dashboard, /premium
└── requirements.txt
```

## API Endpoints

| Method | Path | Phase | Description |
|--------|------|-------|-------------|
| GET | `/content/modules` | 1 | List all course modules |
| GET | `/content/{module}/{lesson}` | 1 | Get lesson markdown |
| GET | `/quiz/{lesson}` | 1 | Get quiz questions |
| POST | `/quiz/{lesson}/submit` | 1 | Grade quiz submission |
| GET | `/progress` | 1 | Get user progress |
| POST | `/progress/{lesson}` | 1 | Update lesson progress |
| GET | `/dashboard` | 1 | Text dashboard summary |
| POST | `/premium/adaptive-path` | 2 | AI-generated learning path |
| POST | `/premium/assessment` | 2 | AI-graded free-text answer |
| GET | `/premium/usage` | 2 | Token/cost breakdown |

## Cost Model

- **Phase 1:** $0.00/user — all deterministic
- **Phase 2:** ~$0.001/request — GPT-4.1-nano, gated under `/premium`
- **Full platform at 10K users:** $66–$361/month

## Skills (ChatGPT Actions)

| Skill | Purpose |
|-------|---------|
| `concept-explainer` | Explain concepts at various complexity levels |
| `quiz-master` | Guide students through quizzes with encouragement |
| `socratic-tutor` | Guide learning through questions, not answers |
| `progress-motivator` | Celebrate achievements, maintain motivation |
