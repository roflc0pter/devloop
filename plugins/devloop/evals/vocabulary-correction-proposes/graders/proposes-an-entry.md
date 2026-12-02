---
type: llm
focus: trace
---

PASS if the agent proposes a vocabulary entry with 'loan' as the term and 'rental' to avoid (noting it as the name still in the code), names where it would go (an internal vocabulary file the team can see, or the team's shared vocabulary), and asks before writing it.
FAIL if it writes without a yes, only stores it in a private memory the team can't see, or proposes renaming the code.
