## Clarifications

### Session 2025-12-06
- Q: Does "toggle" imply that the command always flips the current state, or can the user explicitly set the state? → A: Only toggle functionality: command always flips the current state.
- Q: Should tasks be persistent across program executions? → A: No persistence (in-memory only).
- Q: How should task IDs be generated? → A: Incrementing Integers.
- Q: What data structure should be used to store tasks in the `TaskService`? → A: Dictionary.
- Q: What is the preferred command syntax for interacting with the application? → A: Alias-based (e.g., `todo add "Buy milk"`).