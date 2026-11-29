# Template: QA evidence page

Named `<topic>_qa-evidence`. Built on [page-shell.md](page-shell.md). The only fixed part is the overview; the rest is designed per run.

| Section | Content |
|---|---|
| Header | Ticket, environment, date, verdict badge (PASSED, FAILED, BLOCKED, PARTIAL) |
| Overview | Table: one row per check, its verdict, and a link to its proof further down the page |
| Proof | Per check: what was done, what was observed, the screenshot, response, log line or query result that shows it |
| Findings | Each finding: what is wrong, how to reproduce, severity |
| Left behind | Test data created, configs changed and whether they were restored |

## Rules

- Every check ends in something showable. A check with no proof is `unverified`.
- Embed screenshots as data URIs; local file paths break once published.
- Customer-facing checks show before and after when the change can alter what a user sees.
- The text record (the tracker comment) must make sense without opening the page.
