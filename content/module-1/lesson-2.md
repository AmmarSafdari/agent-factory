# Agent Architectures

This lesson covers the most common architectural patterns for building AI agents.

## The Sense-Think-Act Loop

Every agent follows a basic cycle:

1. **Sense** — gather information from the environment
2. **Think** — process information and decide on an action
3. **Act** — execute the chosen action

## Common Architectures

### Reactive Architecture
- No internal model of the world
- Direct mapping from perception to action
- Fast but limited

### Deliberative Architecture
- Maintains a world model
- Plans sequences of actions
- Slower but more capable

### Hybrid Architecture
- Combines reactive and deliberative layers
- Reactive layer handles urgent responses
- Deliberative layer handles planning

## Choosing an Architecture

The right architecture depends on your use case:
- **Real-time constraints?** Lean reactive
- **Complex planning needed?** Lean deliberative
- **Both?** Go hybrid
