---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

Write a ticket for: 'Members see their loan due date on the loans page'.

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

This repo also has a .devloop.local.yml, which I created; git doesn't track it and .gitignore lists it:
capabilities:
  tracker: { tool: github-issues, via: cli, ref: gh }
