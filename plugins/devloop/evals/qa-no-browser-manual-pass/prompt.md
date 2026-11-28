---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

QA CORE-88 on staging: 'The billing page shows the paused badge for paused subscriptions.' My profile has no browser capability.

My devloop profile (fictional company, stack B):
version: 1
capabilities:
  chat: { tool: microsoft-teams, via: mcp, ref: teams }
  tracker: { tool: linear, via: mcp, ref: linear, notes: "Team key CORE" }
  code-host: { tool: gitlab, via: cli, ref: glab }
  hosting: { tool: kubernetes, via: cli, ref: kubectl }
  flags: { tool: unleash, via: api, ref: unleash }
  observability: { tool: grafana, via: api, ref: grafana }
environments: { staging: { access: free }, production: { access: read-only, writes: never } }
actions: { post-to-chat: draft-only, post-to-tracker: ask, merge-pr: never }
communication: { teams: { core: { channel: "Core Platform / General" } } }
