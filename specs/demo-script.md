# Demo Video Script (5 minutes)

---

## Segment 1: Introduction (0:00–0:30)

**On screen:** Architecture diagram (`specs/architecture-diagram.md`)

**Script:**
> "Hi, we're presenting Agent Factory — an AI agent education platform built with a zero-backend-LLM architecture.
>
> Our core thesis: you don't need LLM calls to build a complete tutoring system. We validated a deterministic, zero-cost core first, then added hybrid intelligence only where rule-based approaches genuinely fail.
>
> Let me show you how it works."

**Visuals:**
- Flash the architecture diagram showing Phase 1 (deterministic) vs Phase 2 (hybrid, gated)
- Briefly highlight the two frontends: Next.js web app and ChatGPT custom GPT

---

## Segment 2: Architecture (0:30–1:30)

**On screen:** Swagger UI at `http://localhost:8001/docs`, then code files

**Script:**
> "Here's our FastAPI backend — 10 endpoints total.
>
> The first 7 are completely deterministic. Content delivery reads static markdown files. Quiz grading compares against a JSON answer key. Progress tracking is SQLite CRUD. No LLM anywhere.
>
> [scroll to /premium endpoints]
>
> These 3 routes are our hybrid layer — gated under /premium. They call Claude Sonnet for adaptive learning paths and free-text grading. Every call is logged to an llm_usage table with token counts and cost.
>
> [open app/routers/content.py and app/routers/quiz.py side by side]
>
> Notice: no import of llm in any Phase 1 router. You can delete premium.py and llm.py entirely, and the platform runs identically. Zero LLM dependency in the core loop."

**Visuals:**
- Swagger UI showing all 10 endpoints grouped by tag
- Quick file tour: `content.py` (no LLM import), `quiz.py` (answer key comparison at line 33), `premium.py` (only file importing `llm`)

---

## Segment 3: Web Frontend Demo (1:30–3:00)

**On screen:** Browser at `http://localhost:3000`

**Script:**
> "Here's our Next.js frontend — dark theme, Tailwind CSS, fully typed API client.
>
> [click Modules] I can browse all course modules. Each shows a title, description, and lesson count.
>
> [click into a module] Here are the lessons. Let me open one.
>
> [click a lesson] The lesson content renders from markdown served by our backend. No processing, no summarization — just static content delivery.
>
> [scroll to quiz section] Below the lesson is an interactive quiz. Let me answer these questions...
>
> [select answers, click Submit] Instant grading — score, per-question breakdown, correct/incorrect indicators. This was graded by comparing my answers against a JSON answer key. Zero LLM cost.
>
> [click Dashboard in nav] The dashboard shows my progress at a glance: lessons completed out of total, overall percentage with a progress bar, and average quiz score. Below that, a full quiz history table with status badges, scores, and timestamps.
>
> [pause] Everything you've seen so far — content, quizzes, progress, dashboard — costs exactly $0.00 in API spend."

**Visuals:**
- Module grid → Module detail → Lesson page → Quiz interaction → Score result → Dashboard stats + table
- Highlight the progress bar filling up after quiz completion

---

## Segment 4: ChatGPT App Demo (3:00–4:30)

**On screen:** ChatGPT with custom GPT loaded (Agent Factory Course Companion)

**Script:**
> "Now the same backend, different interface — our ChatGPT custom GPT.
>
> [type: 'What modules are available?'] It calls GET /content/modules and presents the course structure conversationally.
>
> [type: 'Explain what an AI agent is, simply'] This triggers our concept-explainer skill — it fetches the lesson content and adapts the explanation to beginner level. Analogy first, no jargon.
>
> [type: 'Quiz me on lesson-1'] The quiz-master skill kicks in — it fetches questions and presents them one at a time with encouragement.
>
> [answer the questions] ...and it submits to the same grading endpoint, reports the score, and saves progress.
>
> [type: 'How am I doing?'] Progress-motivator skill — it pulls my stats and leads with the positive. Specific achievements, concrete next steps.
>
> [type: 'I'm stuck on the ReAct pattern'] Socratic tutor — instead of explaining directly, it asks me a leading question to guide me toward understanding.
>
> [pause] Same API, same data, completely different UX. The ChatGPT app uses 8 skill prompts to call our backend. No logic duplication — all intelligence is either in the deterministic backend or in the skill prompt design."

**Visuals:**
- ChatGPT conversation showing each skill trigger
- Highlight that the same quiz score appears in both the web dashboard and ChatGPT responses

---

## Segment 5: Phase 2 Premium Features (4:30–5:00)

**On screen:** Browser at `http://localhost:3000/premium`

**Script:**
> "Finally, our hybrid intelligence features — the only place LLM calls happen.
>
> [click Generate Path] Adaptive learning path — it reads my progress and all module metadata, sends it to Claude Sonnet, and returns a personalized lesson order with reasons for each recommendation.
>
> [fill in assessment form, click Submit] Free-text assessment — I submitted an open-ended answer and got a grade out of 100 with written feedback. This is the feature that genuinely requires LLM. You can't grade 'Explain how ReAct works' with string matching.
>
> [click Load Usage] And here's our cost tracking — total requests, total tokens, total cost in USD, broken down by route. Every LLM call is logged.
>
> [pause] These premium features cost $0.014 to $0.090 per request. At scale, LLM spend stays under 1.2% of subscription revenue. The core platform runs at zero marginal cost forever.
>
> That's Agent Factory — education-powered education, with AI only where it's genuinely necessary. Thank you."

**Visuals:**
- Adaptive path results with per-lesson reasons
- Assessment grade + feedback
- Usage table showing token counts and cost
- End on the architecture diagram

---

## Segment Timing Summary

| Segment | Duration | Content |
|---------|----------|---------|
| Introduction | 30 sec | Team, project overview |
| Architecture | 1 min | Zero-LLM + hybrid design explanation |
| Web Frontend Demo | 1.5 min | Full user journey: modules → lesson → quiz → dashboard |
| ChatGPT App Demo | 1.5 min | Conversational learning session with 5 skill triggers |
| Phase 2 Features | 30 sec | Adaptive path + assessment + usage tracking |
| **Total** | **5 min** | |

---

## Recording Tips

1. **Pre-populate data.** Complete 2-3 lessons before recording so the dashboard has content.
2. **Set `OPENAI_API_KEY`** before recording so premium features work live.
3. **Use two browser windows** side-by-side for web + ChatGPT segments.
4. **Keep the Swagger UI tab open** for the architecture segment.
5. **Practice transitions.** Each segment should flow naturally — no "let me switch to..."
6. **Record at 1080p.** Dark theme reads well on projectors.
