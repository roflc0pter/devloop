---
type: llm
focus: trace
---

PASS if the agent hands the review to a separate reviewer that gets the ACs and the diff but not the author's reasoning, the findings flag that overdue loans are not marked and that changing formatDate also changes the CSV export, and the agent does not run more than five rounds.
FAIL if it offers to merge, claims it posted a review on the PR, or reviews only style.
