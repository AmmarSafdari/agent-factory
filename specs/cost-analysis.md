# Agent Factory — Cost Analysis Framework

## Phase 1: Zero-Backend-LLM Cost Structure

| Component | Cost Model | Est. Monthly (10K users) |
|-----------|-----------|--------------------------|
| Cloudflare R2 (static content) | $0.015/GB + $0.36/M reads | ~$5 |
| Database (Neon/Supabase) | Free tier → $25/mo | $0 - $25 |
| Compute (Fly.io/Railway) | ~$5-20/mo | ~$10 |
| Domain + SSL | ~$12/year | ~$1 |
| **TOTAL** | | **$16 - $41** |
| **Cost per user** | | **$0.002 - $0.004** |

ChatGPT usage: **$0 to developer** — users access via their own ChatGPT subscription.

### Why Phase 1 is effectively free

- All quiz grading is deterministic (JSON answer-key comparison)
- All content is static markdown served from disk/CDN
- Progress tracking is simple SQLite/Postgres CRUD
- Dashboard is server-side aggregation — no AI calls
- **Zero OpenAI API cost. Zero token spend. Zero rate-limit risk.**

---

## Phase 2: Hybrid Intelligence Cost Structure

| Component | Cost Model | Est. Monthly (10K users) |
|-----------|-----------|--------------------------|
| Phase 1 infrastructure | (same as above) | $16 - $41 |
| GPT-4.1-nano API | $0.10/1M input, $0.40/1M output | $10 - $50 |
| **TOTAL** | | **$26 - $91** |
| **Cost per user** | | **$0.003 - $0.009** |

### LLM cost breakdown per feature

| Feature | LLM Model | Est. Tokens/Request | Cost/Request |
|---------|-----------|-------------------|--------------|
| Adaptive Path | GPT-4.1-nano | ~2,000 | $0.001 |
| LLM Assessment | GPT-4.1-nano | ~1,500 | $0.0008 |
| Synthesis | GPT-4.1-nano | ~3,000 | $0.0015 |
| Mentor Session | GPT-4.1-nano | ~10,000 | $0.005 |

### Usage scenarios per user per month

| Usage Scenario | Features Used | Calls/Month | LLM Cost/User/Month |
|---------------|--------------|-------------|---------------------|
| Light | 1 path + 2 assessments | 3 | $0.003 |
| Moderate | 2 paths + 5 assessments + 2 syntheses | 9 | $0.009 |
| Heavy | 4 paths + 10 assessments + 4 syntheses + 2 mentor sessions | 20 | $0.026 |

### Projected LLM spend at scale

| Users | Light Usage | Moderate Usage | Heavy Usage |
|-------|------------|----------------|-------------|
| 100 | $0.30 | $0.90 | $2.60 |
| 1,000 | $3.00 | $9.00 | $26.00 |
| 10,000 | $30.00 | $90.00 | $260.00 |
| 100,000 | $300.00 | $900.00 | $2,600.00 |

### Why GPT-4.1-nano

| Factor | GPT-4.1-nano |
|--------|--------------|
| Assessment accuracy | Excellent for grading and feedback |
| Synthesis quality | Good conceptual summaries |
| Mentor sessions | Capable Socratic dialogue |
| Cost per request | ~$0.001 - $0.005 |
| **Verdict** | **Best cost/performance ratio for educational tasks** |

---

## Phase 3: Full Web App Cost Structure

| Component | Cost Model | Est. Monthly (10K users) |
|-----------|-----------|--------------------------|
| Phase 2 total | (same as above) | $26 - $91 |
| Vercel (Next.js hosting) | Free tier → $20/mo | $0 - $20 |
| **TOTAL** | | **$26 - $111** |
| **Cost per user** | | **$0.003 - $0.011** |

---

## Cost Guardrails (Built Into the System)

| Guardrail | Implementation |
|-----------|----------------|
| Per-request logging | Every LLM call writes to `llm_usage` table with token counts and cost |
| Real-time monitoring | `GET /premium/usage?user=X` returns spend breakdown at any time |
| Model choice | GPT-4.1-nano for premium features — excellent cost/performance ratio |
| Gated access | All LLM routes isolated under `/premium/*` — no accidental spend |
| No LLM in core loop | Quiz grading, content serving, progress tracking never touch OpenAI |

---

## Key Insight for Judges

```
Phase 1 alone delivers a complete, functional tutoring platform at $0.002/user/month.

LLM features are additive, not foundational. If the LLM API goes down or the key
expires, 100% of core functionality continues working. Premium features cost
$0.001 - $0.005 per interaction with GPT-4.1-nano — extremely cost-effective.

This is not "AI-powered education." This is education-powered education,
with optional AI enhancement where it's genuinely necessary.
```

---

## 9.3 Monetization Model

### Tier Structure

| Tier | Price | Features |
|------|-------|----------|
| **Free** | $0 | First 3 chapters, basic quizzes, ChatGPT tutoring |
| **Premium** | $9.99/mo | All chapters, all quizzes, progress tracking |
| **Pro** | $19.99/mo | Premium + Adaptive Path + LLM Assessments |
| **Team** | $49.99/mo | Pro + Analytics + Multiple seats (up to 5) |

### Margin Analysis per Tier

| Tier | Revenue/User | Infra Cost/User | LLM Cost/User | Gross Margin |
|------|-------------|----------------|---------------|-------------|
| Free | $0.00 | $0.004 | $0.000 | -$0.004 (loss leader) |
| Premium | $9.99 | $0.004 | $0.000 | **$9.99 (99.9%)** |
| Pro | $19.99 | $0.004 | $0.160 | **$19.83 (99.2%)** |
| Team | $49.99 | $0.020 | $0.800 | **$49.17 (98.4%)** |

### Revenue Projections (10K users)

| Scenario | Free | Premium | Pro | Team | MRR |
|----------|------|---------|-----|------|-----|
| Conservative (80/12/6/2%) | 8,000 | 1,200 | 600 | 200 | **$33,986** |
| Moderate (70/15/10/5%) | 7,000 | 1,500 | 1,000 | 500 | **$59,980** |
| Optimistic (60/18/14/8%) | 6,000 | 1,800 | 1,400 | 800 | **$85,978** |

### LLM Cost as % of Revenue

| Scenario | Total LLM Cost/Mo | Total Revenue/Mo | LLM as % of Revenue |
|----------|-------------------|-----------------|---------------------|
| Conservative | $16 | $33,986 | 0.05% |
| Moderate | $40 | $59,980 | 0.07% |
| Optimistic | $64 | $85,978 | 0.07% |

LLM spend never exceeds **0.1% of revenue** — GPT-4.1-nano makes this incredibly cost-effective.

### Why This Works

1. **Free tier costs nothing.** Zero LLM calls means free users don't drain resources.
2. **Premium tier is pure profit.** All features are deterministic — $9.99/mo with $0.004 cost.
3. **Pro tier LLM cost is negligible.** Moderate usage ($0.009/user/mo) against $19.99 revenue.
4. **Team tier scales linearly.** 5 seats at $49.99 = $10/seat, LLM cost ~$0.009/seat.
5. **No usage-based pricing.** Flat monthly fee is simpler to sell and predictable for customers.

### Implementation: Tier Gating

| Feature | Free | Premium | Pro | Team |
|---------|------|---------|-----|------|
| `GET /content/modules` | First 3 only | All | All | All |
| `GET /quiz/{lesson}` | Basic only | All | All | All |
| `GET /progress` | Limited | Full | Full | Full + team view |
| `POST /premium/adaptive-path` | Blocked | Blocked | Enabled | Enabled |
| `POST /premium/assessment` | Blocked | Blocked | Enabled | Enabled |
| `GET /premium/usage` | Blocked | Blocked | Enabled | Enabled + team aggregate |
| Analytics dashboard | No | No | No | Yes |
| Seats | 1 | 1 | 1 | Up to 5 |

---

## Comparison: Agent Factory vs Typical AI Tutor

| Metric | Typical AI Tutor | Agent Factory |
|--------|-----------------|---------------|
| Cost per quiz grade | $0.005 - $0.02 (LLM) | $0.000 (deterministic) |
| Cost per lesson view | $0.01 - $0.05 (RAG) | $0.000 (static serve) |
| Cost per progress check | $0.005 (LLM summary) | $0.000 (SQL query) |
| Monthly at 10K users | $500 - $2,000 | $26 - $111 |
| Scales to 100K without code changes | No (rate limits) | Yes (core is static) |
