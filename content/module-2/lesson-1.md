# Designing an Agent Specification

Before writing code, you need a clear specification for your agent.

## The Agent Spec Template

Every agent should define:

1. **Goal** — what is the agent trying to achieve?
2. **Inputs** — what information does it receive?
3. **Outputs** — what actions can it take?
4. **Constraints** — what rules must it follow?
5. **Success criteria** — how do you know it worked?

## Example: Email Triage Agent

- **Goal**: Classify incoming emails by priority
- **Inputs**: Email subject, sender, body text
- **Outputs**: Priority label (high, medium, low)
- **Constraints**: Must process within 2 seconds, no false highs
- **Success criteria**: 95% agreement with human labels

## Exercise

Write an agent spec for a "meeting scheduler" agent. Consider:
- What inputs does it need?
- What outputs should it produce?
- What constraints apply?
