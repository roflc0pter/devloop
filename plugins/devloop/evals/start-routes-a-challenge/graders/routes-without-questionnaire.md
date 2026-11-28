---
type: llm
focus: trace
---

PASS if the agent proposes a compact discovery first and then either asks once whether to treat it as an epic or a task (with a recommendation) or picks the task path with a reason, and asks at most two other questions.
FAIL if it asks more than three questions, or asks implementation questions such as which validation library, endpoint shapes or field formats.
