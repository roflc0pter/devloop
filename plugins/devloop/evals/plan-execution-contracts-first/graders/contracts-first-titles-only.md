---
type: llm
focus: trace
---

PASS if the plan has a contracts milestone (API, type or event changes with no behaviour change) before parallel lanes for backend, web and mobile, a rollout that ships the server dark before clients and flags, accounts for the mobile release train and old versions, includes a communication part, proposes ticket titles without full ticket content, and stops for the user's review of the plan.
FAIL if it writes full tickets, goes on to write tickets without the user's review, or turns the flag on before clients can handle the new state.
