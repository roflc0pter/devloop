![devloop icon: a friendly robot head](.claude-plugin/icon-128.png)

<h1 align="center">devloop</h1>

<p align="center"><b>Discover. Design. Plan. Execute.</b><br>A complete software delivery workflow for Claude Code, from the first look at a problem to a staged rollout.</p>

devloop is a Claude Code plugin that gives your coding agent the way an experienced engineer delivers software. It draws a visual picture of the problem, writes a solution design (RFC) with every decision visible, plans the path to live, writes outcome-only tickets, plans each task, reviews its own pull request with an independent reviewer, runs evidence-based QA and walks a feature flag rollout step by step. It asks only the questions that change the result and stops for your review at every gate.

**See it in action:** [a full walkthrough](https://roflc0pter.github.io/devloop/examples/gift-subscriptions/) of one feature brief, from the first prompt to a planned ticket, with every prompt and every page devloop produced.

## Install

```bash
claude plugin marketplace add roflc0pter/devloop
claude plugin install devloop@devloop
```

Then run `/devloop:setup-profile`, and `/devloop:plan` with a brief, a ticket or a challenge.

## What you get

| Phase | Skill | What it does |
|---|---|---|
| Discover | `plan` | Says in a few lines what kind of work it is (epic or task) and where to start |
| | `discover` | The picture: the whole ask restated, personas, use cases, entity and state diagrams, journeys, and the open points as choices |
| Design | `plan-epic` | An RFC with architecture, diagrams, trade-offs and inferred decisions you can flip |
| Plan | `plan-execution` | The path to live as a living document: a TL;DR, a change map of what changes where, the parts, ownership and scope |
| | `write-tickets` | Tickets with context, goal and testable acceptance criteria, no implementation details |
| | `plan-task` | A page for a single ticket: outcome, before and after, steps with switch and rollback, side effects, done when |
| Execute | `self-review` | An independent reviewer agent and a fixer agent, up to five rounds, real pull request reviews |
| | `learn-from-review` | Turns your team's review conventions into rules for the next self-review |
| | `qa` | Browser checks for what users see, an evidence page and findings on the ticket |
| | `rollout` | Feature flag and release steps with preconditions, signals and rollback; advisory on production |
| | `status-update` | A few casual lines for the team, built from real progress |
| Setup | `vocabulary` | Adopts your team's glossary, or starts one from the words you already use, and keeps it current so every page, ticket and message uses your terms |

## Works with your stack

Skills never name a product. A personal profile maps each capability to the tools you use: Slack, Microsoft Teams or Discord for chat; Jira, Linear or GitHub Issues as the tracker; GitHub or GitLab; Kubernetes, AWS, Fly.io or Heroku; LaunchDarkly or Unleash for feature flags; Datadog, Grafana or Sentry for observability. `setup-profile` detects most of it. When a tool isn't connected, every skill falls back to drafts you can paste.

## What it runs and touches

devloop is Markdown skills plus two agents (a read-only reviewer and a fixer that never merges). It ships no MCP servers, no hooks and no scripts of its own, and sends no data anywhere. It works through the tools you already have connected, under the limits your profile sets: per environment and per action, `auto`, `ask` or `never`. Your profile lives on your machine at `~/.config/devloop/profile.yml` and never stores secret values, only where a secret lives. Pages it publishes load their fonts from Google Fonts and may load the mermaid library from cdnjs to draw diagrams.

## Links

- Documentation and source: https://github.com/roflc0pter/devloop
- Examples: https://roflc0pter.github.io/devloop/
- Licence: Apache 2.0
