from pydantic import BaseModel


class ModuleInfo(BaseModel):
    slug: str
    title: str
    order: int
    description: str
    lessons: list[str]


class LessonContent(BaseModel):
    module: str
    lesson: str
    content: str


class QuizQuestion(BaseModel):
    id: str
    question: str
    options: list[str]


class QuizSubmission(BaseModel):
    answers: dict[str, str]  # question id -> chosen answer


class QuizResult(BaseModel):
    lesson: str
    total: int
    correct: int
    score: float
    details: list[dict]


class ProgressEntry(BaseModel):
    lesson: str
    completed: bool
    score: float | None = None
    updated_at: str | None = None


class ProgressUpdate(BaseModel):
    completed: bool = True
    score: float | None = None


# --- Premium models ---

class AssessmentRequest(BaseModel):
    lesson: str
    question: str
    answer: str


class PathStep(BaseModel):
    module: str
    lesson: str
    reason: str


class AdaptivePathResponse(BaseModel):
    path: list[PathStep]
    tokens_used: int


class AssessmentResponse(BaseModel):
    grade: int
    feedback: str
    tokens_used: int


class UsageBreakdown(BaseModel):
    route: str
    requests: int
    tokens: int
    cost_usd: float


class UsageResponse(BaseModel):
    total_requests: int
    total_tokens: int
    total_cost_usd: float
    breakdown: list[UsageBreakdown]
