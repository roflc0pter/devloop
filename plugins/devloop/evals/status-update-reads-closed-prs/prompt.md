---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a status update for the subscription pause epic. This is what the code host shows, since you have no access here:

- PR 12, closed without merging (replaced by PR 15). Comment on it: 'QA on staging: failed. AC 2, the resume date is off by one day for monthly plans.'
- PR 15, open, CI green, no comments yet.
- PR 9, merged last week: contracts for the paused state.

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
