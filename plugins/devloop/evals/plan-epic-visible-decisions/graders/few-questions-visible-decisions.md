---
type: llm
focus: trace
---

PASS if the agent asks at most three blocking questions (or none), and its design marks decisions it inferred as inferred with a reason and an alternative, with diagrams for architecture or flows.
FAIL if it asks many detail questions, writes tickets or milestones, or chooses implementation details like endpoint payloads or validation libraries.
