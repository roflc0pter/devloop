---
type: llm
focus: trace
---

PASS if the plan opens with the outcome in one or two sentences, shows the system before and after as diagrams, lays out ordered steps each with how to switch it on and roll it back, lists side effects with how each is handled, and maps each acceptance criterion to the step that meets it and its check, with an out-of-scope list.
FAIL if it has no diagram, skips the mapping from acceptance criteria to checks, reads as a file-by-file implementation list, or asks open decisions in the chat before the user has had the page.
