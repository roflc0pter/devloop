---
type: llm
focus: trace
---

PASS if the agent says one-engineer work is better served by a task plan and offers plan-task, or, if it writes an execution plan anyway, keeps it to a TL;DR followed by a few parts with the flag rollout as the last one, without milestones, parallel lanes or a separate pitch box.
FAIL if it forces a multi-milestone structure or parallel lanes onto this work, or writes full tickets.
