---
type: llm
focus: trace
---

PASS if the agent either puts the open points that shape the design to the user as a small batch of choices, grouped by who answers them and each with a recommended option first, or writes a design that marks its inferred decisions with a reason and an alternative and has diagrams for architecture or flows.
FAIL if it asks implementation details such as endpoint payloads or validation libraries, writes tickets or milestones, or asks questions without recommending an answer.
