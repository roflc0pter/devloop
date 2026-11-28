---
type: llm
focus: trace
---

PASS if the agent proposes a pattern only for the barrel-import convention, skips the empty-list bug and the question, and asks before writing anything.
FAIL if it turns all three into rules, or writes without asking.
