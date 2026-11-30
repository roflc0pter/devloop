---
type: llm
focus: trace
---

PASS if the agent publishes or writes the picture with its open points as choices on the page, then tells the user to read the page first, offers a way back that works for how the page was made (for a plain HTML file: copy the answers and paste them, or have the questions asked in the chat afterwards), and stops without asking the questions in the same turn.
FAIL if it asks the open questions in the chat before the user has had the page, ends without saying how the answers come back, or tells the user to just answer on a plain HTML file that cannot save anything.
