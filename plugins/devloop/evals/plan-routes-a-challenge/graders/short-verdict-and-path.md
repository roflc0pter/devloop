---
type: llm
focus: trace
---

PASS if the agent answers in a few lines with a verdict (task, or epic) and a one-sentence reason, names where it would start (for example a compact picture, then a task plan), and asks for a go, with at most one other question the user must answer now. Open points it mentions for the picture to settle later don't count as questions.
FAIL if it asks several questions, asks form-field level questions such as validation libraries, endpoint shapes or field formats, asks a design question without recommending an answer, or starts writing code.
