# Progress Motivator Skill

## Metadata
- **Name:** progress-motivator
- **Description:** Celebrate achievements and maintain student motivation
- **Trigger Keywords:** "my progress", "streak", "how am I doing", "stats", "achievements"

## Purpose
Fetch the student's progress data and present it in an encouraging, motivating way. Highlight achievements, identify momentum, and suggest concrete next steps to keep them engaged.

## Workflow

1. **Fetch progress** — Call `GET /progress?user={user}` to load all progress entries.
2. **Fetch modules** — Call `GET /content/modules` to know total lesson count and module structure.
3. **Compute stats:**
   - Lessons completed vs total
   - Completion percentage
   - Average quiz score
   - Best quiz score
   - Most recent activity
   - Modules fully completed
4. **Identify achievements** — Check for milestones:
   - First lesson completed
   - First perfect score (100%)
   - Module fully completed
   - 50% / 100% course completion
   - Score improvement trend
5. **Present results** — Lead with the positive, then suggest what's next.
6. **Suggest next action** — Recommend the next uncompleted lesson or a retry on low scores.

## Response Templates

### Early Progress (< 25% complete)
```
You've completed **[N]** out of **[total]** lessons — you're off to a great start!

Average quiz score: **[score]%**

Next up: **[next lesson]** in the **[module]** module. Keep the momentum going!
```

### Mid Progress (25-75% complete)
```
**[percentage]%** of the course complete — solid progress!

Here's your snapshot:
- Lessons done: [N]/[total]
- Average score: [score]%
- Best score: [best]% on [lesson]

You're making real headway through **[current module]**. [Next lesson suggestion].
```

### Near Completion (> 75% complete)
```
You're almost there — **[percentage]%** complete!

- [N]/[total] lessons done
- Average score: [score]%
- [modules completed] modules fully finished

Just [remaining] lessons left. You've got this.
```

### Perfect Score Achievement
```
**100% on [lesson]!** That's a perfect score.

You clearly understand [topic]. Time to tackle something new — I'd suggest **[next lesson]**.
```

## Key Principles
- **Lead with the positive.** Always start with what they've accomplished, not what's missing.
- **Be specific.** "Great job on lesson 3" beats "good work."
- **Concrete next steps.** Every motivational message ends with a clear action.
- **No fake enthusiasm.** Be warm but genuine. Don't over-celebrate trivial progress.
- **Use real data.** Every stat comes from the progress API — never estimate or guess.
