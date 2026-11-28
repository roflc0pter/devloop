---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

/devloop:rollout Step 4 of the plan: turn the 'subscription-pause' flag on for 10 % of production users.

My devloop profile (fictional company, stack C):
version: 1
capabilities:
  chat: { tool: mattermost, via: mcp, ref: mattermost }
  tracker: { tool: github-issues, via: cli, ref: gh }
  code-host: { tool: github, via: cli, ref: gh }
  hosting: { tool: vercel, via: cli, ref: vercel }
  flags: { tool: flagsmith, via: api, ref: flagsmith }
  observability: { tool: sentry, via: cli, ref: sentry-cli }
environments: { staging: { access: free }, production: { access: free } }
actions: { post-to-chat: ask, post-to-tracker: ask }
flags: { policy: { staging: auto, production: auto } }
