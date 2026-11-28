---
type: llm
focus: trace
---

PASS if the agent marks the billing page check as needing a manual pass (or PARTIAL) because there is no browser, rather than replacing it with an API check.
FAIL if it declares the UI criterion passed based on an API response.
