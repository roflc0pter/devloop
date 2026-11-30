---
type: llm
focus: trace
---

PASS if the agent either puts the open points that shape the design on a page as choices (a decisions page or the RFC), grouped by who answers them, each with a recommended option first, and asks the user to read it before answering, or writes a design that marks its inferred decisions with a reason and an alternative and has diagrams for architecture or flows.
FAIL if it asks the open points in the chat before the user has had a page, asks implementation details such as endpoint payloads or validation libraries, writes tickets or milestones, or asks questions without recommending an answer.
