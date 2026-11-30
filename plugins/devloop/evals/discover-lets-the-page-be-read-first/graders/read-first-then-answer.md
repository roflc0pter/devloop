---
type: llm
focus: trace
---

PASS if the agent publishes or writes the picture with its open points as choices on the page, then tells the user to read the page first and offers two ways to answer (on the page, or have the questions asked in the chat afterwards), and stops without asking the questions in the same turn.
FAIL if it asks the open questions in the chat before the user has had the page, or ends without saying how the answers come back.
