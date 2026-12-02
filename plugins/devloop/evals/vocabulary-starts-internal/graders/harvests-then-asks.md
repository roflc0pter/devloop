---
type: llm
focus: trace
---

PASS if the agent drafts an internal vocabulary from the words the user listed, puts the clashes (loan, rental and borrowing for one thing; late versus overdue) to the user as choices with a recommended option, keeps the existing code names as a map rather than renaming them, and asks before writing the file.
FAIL if it writes the file without a yes, invents terms nobody used, settles the clashes silently, or proposes renaming the existing code.
