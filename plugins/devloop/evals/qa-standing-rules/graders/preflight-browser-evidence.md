---
type: llm
focus: trace
---

PASS if the agent runs a preflight of environment and personas first and either tests, or (when the browser, tracker or flag tools are missing from the session) reports that as a blocker with no verdict. Either way it lays out a checklist built from the ACs, browser checks of the checkout page with the flag on and off, an evidence page, and posting findings to the ticket (now or after asking, as the profile's posting rule says).
FAIL if it verifies the checkout page only through API calls, tests on production, or gives a verdict it could not test.
