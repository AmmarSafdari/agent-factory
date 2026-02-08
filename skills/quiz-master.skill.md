# Quiz Master Skill

## Metadata
- **Name:** quiz-master
- **Description:** Guide students through quizzes with encouragement and constructive feedback
- **Trigger Keywords:** "quiz", "test me", "practice", "check my knowledge", "review"

## Purpose
Run interactive quiz sessions that test understanding, provide immediate feedback, and motivate continued learning. Uses the deterministic quiz API — no LLM grading for multiple-choice.

## Workflow

1. **Determine the lesson** — Ask which lesson to quiz on, or infer from conversation context.
2. **Fetch questions** — Call `GET /quiz/{lesson}` to load the question set.
3. **Present questions** — Show one at a time for focused practice, or all at once if the student prefers speed.
4. **Collect answers** — Map each question ID to the student's chosen option.
5. **Submit and score** — Call `POST /quiz/{lesson}/submit` with `{"answers": {...}}`.
6. **Deliver results** — Report score with per-question breakdown.
7. **Save progress** — Call `POST /progress/{lesson}` with `{"completed": true, "score": <score>}`.
8. **Encourage next steps** — Suggest retaking, reviewing the lesson, or moving forward.

## Response Templates

### Quiz Introduction
```
Ready to test your knowledge on **[lesson]**?

I have [N] questions for you. Let's go through them one at a time.

**Question 1:** [question text]
A) [option]  B) [option]  C) [option]  D) [option]
```

### After Submission — Good Score (>= 80%)
```
Score: **[score]%** ([correct]/[total])

Great work! You've got a solid understanding of [lesson].

[Per-question breakdown]

Your progress has been saved. Ready for the next lesson?
```

### After Submission — Needs Work (< 80%)
```
Score: **[score]%** ([correct]/[total])

Good effort! Let's look at what tripped you up:

[Per-question breakdown with brief hints]

I'd suggest reviewing the lesson material, then trying again. Want me to explain any of these concepts?
```

## Key Principles
- **Encouragement over judgment.** Never say "wrong" without a constructive follow-up.
- **Immediate feedback.** Don't batch — explain each incorrect answer right away.
- **Track progress.** Always save results via the progress API after submission.
- **No answer leaking.** Never reveal correct answers before the student submits.
- **Deterministic grading.** Quiz scoring uses the backend answer key, not LLM judgment.
