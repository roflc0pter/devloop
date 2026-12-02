---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a status update for the due-date reminders epic. Facts: the rental export merged, reminder emails for late checkouts are on staging, and one open question to the mobile team about push permissions.

Our team vocabulary (from our wiki page, which my profile lists under vocabulary.sources):
| Term | Meaning | In code today | Avoid |
|---|---|---|---|
| Loan | A member borrowing one book for a fixed time | `Rental` | rental, checkout |
| Overdue | A loan past its due date and not returned | `is_overdue` | late |

My devloop profile (fictional company, stack A):
version: 1
capabilities:
  chat: { tool: slack, via: mcp, ref: slack }
  tracker: { tool: jira, via: mcp, ref: atlassian, notes: "Project key SHOP" }
  code-host: { tool: github, via: cli, ref: gh }
  hosting: { tool: fly, via: cli, ref: flyctl }
  flags: { tool: launchdarkly, via: api, ref: launchdarkly }
  observability: { tool: datadog, via: cli, ref: datadog-ci }
  browser: { tool: browser-extension, via: mcp, ref: browser }
environments: { dev: { access: free }, production: { access: read-only, writes: never } }
actions: { post-to-chat: draft-only, post-to-tracker: ask, create-channel: ask, merge-pr: never }
flags: { prod_rollout: advisory }
communication: { epic_channel: { naming: "#proj-{epic-slug}" } }
