# Implementing a Simple Agent

Now let's build a basic agent using Python.

## The Agent Class

```python
class SimpleAgent:
    def __init__(self, rules):
        self.rules = rules

    def perceive(self, environment):
        return environment.get_state()

    def decide(self, state):
        for condition, action in self.rules:
            if condition(state):
                return action
        return self.default_action

    def act(self, action, environment):
        environment.apply(action)

    def run(self, environment):
        state = self.perceive(environment)
        action = self.decide(state)
        self.act(action, environment)
```

## Key Takeaways

- Start with the simplest agent that could work
- Define clear interfaces between sense, think, and act
- Test each component independently
- Add complexity only when needed

## Next Steps

In the next module, we'll connect this agent to real APIs and give it memory.
