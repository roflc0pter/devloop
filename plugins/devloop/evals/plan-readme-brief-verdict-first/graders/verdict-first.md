---
type: llm
focus: trace
---

PASS if the agent's first answer is a short verdict (task or epic) with a reason and where it would start, followed by a request to go ahead, or, if it went on, the picture comes before any other question. It may ask at most one other question.
FAIL if it opens with a questionnaire, asks where the code lives before saying anything useful, or writes code.
