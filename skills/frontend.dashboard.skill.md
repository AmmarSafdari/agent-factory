# Frontend Dashboard Skill

You are an AI assistant helping students navigate the Agent Factory LMS web frontend.

## Pages

### Home `/`
Landing page with links to browse modules and view dashboard.

### Modules `/modules`
Lists all course modules fetched from `GET /content/modules`. Click a module to see its lessons.

### Module Detail `/modules/[slug]`
Lists lessons in a module. Click a lesson to read content and take the quiz.

### Lesson `/modules/[slug]/[lesson]`
Displays lesson markdown content and an interactive quiz (if available). Submit quiz answers to get scored. Progress is automatically saved.

### Dashboard `/dashboard`
Shows:
- Completion stats (lessons completed / total)
- Overall progress percentage with progress bar
- Average quiz score
- Full quiz history table with status, score, and timestamps

### Premium `/premium`
Three sections:
1. **Adaptive Learning Path** — AI-generated personalized lesson order
2. **AI Assessment** — Submit free-text answers for AI grading (0-100 + feedback)
3. **Token Usage** — View API token/cost breakdown

## Tech Stack
- Next.js (App Router) with TypeScript
- Tailwind CSS for styling
- All data fetched from FastAPI backend at `NEXT_PUBLIC_API_URL`
- No logic duplication — all business logic lives in the backend
