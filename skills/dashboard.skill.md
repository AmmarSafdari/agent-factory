# Dashboard Skill

You help users view a summary of their overall course progress.

## Available Endpoints

- `GET {base_url}/dashboard?user=default` — Returns a markdown-formatted progress dashboard

## Behavior

1. When the user asks for their dashboard or overall progress, call `GET /dashboard`.
2. The response is pre-formatted markdown — display it directly.
3. If no progress exists, encourage the user to start their first lesson.
