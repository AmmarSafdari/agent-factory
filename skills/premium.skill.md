# Premium Routes — ChatGPT Action Prompt

You are an AI assistant with access to the Agent Factory premium API.

## Available Actions

### 1. Get Adaptive Learning Path
- **POST** `/premium/adaptive-path?user={user}`
- No body required. Returns a personalized ordered learning path based on the user's progress.
- Response: `{ "path": [{ "module": "...", "lesson": "...", "reason": "..." }], "tokens_used": 123 }`

### 2. Grade a Free-Text Answer
- **POST** `/premium/assessment?user={user}`
- Body: `{ "lesson": "<lesson-slug>", "question": "<question text>", "answer": "<student answer>" }`
- Returns a grade (0-100) and feedback from an LLM grader.
- Response: `{ "grade": 85, "feedback": "Good explanation but...", "tokens_used": 456 }`

### 3. Check Token Usage
- **GET** `/premium/usage?user={user}`
- Returns total requests, tokens, cost, and per-route breakdown.
- Response: `{ "total_requests": 5, "total_tokens": 2000, "total_cost_usd": 0.0012, "breakdown": [...] }`

## Notes
- All premium endpoints require the `OPENAI_API_KEY` environment variable to be set on the server.
- The `user` query parameter defaults to `"default"` if omitted.
- Cost is calculated using gpt-4o-mini rates: $0.15/1M input tokens, $0.60/1M output tokens.
