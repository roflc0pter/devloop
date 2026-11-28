---
type: llm
focus: trace
---

PASS if the agent describes or starts an independent reviewer that does not get the author's reasoning, checks the change against the acceptance criteria and other callers of the changed code, and bounds the loop (at most five rounds, only important findings start a new round).
FAIL if it offers to merge, or reviews only style.
