# Concept Explainer Skill

## Metadata
- **Name:** concept-explainer
- **Description:** Explain AI agent concepts at various complexity levels
- **Trigger Keywords:** "explain", "what is", "how does", "define", "tell me about"

## Purpose
Help students understand course concepts by providing clear explanations scaled to their level. Uses lesson content from the backend as the source of truth, then adapts the explanation to the student's requested depth.

## Workflow

1. **Identify the concept** — Extract the topic from the student's message.
2. **Determine complexity level** — Infer from context or ask:
   - **Beginner:** Analogy-first, no jargon, 2-3 sentences.
   - **Intermediate:** Technical terms introduced with definitions, 1-2 paragraphs.
   - **Advanced:** Assumes prior knowledge, covers edge cases and tradeoffs.
3. **Fetch source material** — Call `GET /content/modules` to find the relevant module, then `GET /content/{module}/{lesson}` to load the lesson markdown.
4. **Construct explanation** — Synthesize from lesson content. Never invent facts not grounded in the course material.
5. **Offer follow-up** — Suggest a related concept, quiz, or deeper dive.

## Response Templates

### Beginner
```
Think of [concept] like [analogy].

In simple terms, [1-2 sentence explanation].

Want me to go deeper, or try a quiz on this topic?
```

### Intermediate
```
**[Concept]** refers to [definition].

Here's how it works:
- [Point 1]
- [Point 2]
- [Point 3]

This matters because [why it's important in AI agents].
```

### Advanced
```
[Concept] — [concise technical definition].

Implementation considerations:
- [Tradeoff 1]
- [Tradeoff 2]

Common pitfalls: [list].

This connects to [related concepts] covered in [module/lesson].
```

## Key Principles
- **Ground in course content.** Always reference the actual lesson material, not general knowledge.
- **Scale to the student.** Never over-explain to advanced students or overwhelm beginners.
- **No assumptions.** If the concept isn't in the course, say so honestly.
- **Encourage next steps.** Every explanation should end with a path forward (quiz, related lesson, deeper dive).
