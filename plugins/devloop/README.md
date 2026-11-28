<p align="center"><img src=".claude-plugin/icon.png" alt="devloop icon: a friendly robot head" width="112"></p>

<h1 align="center">devloop</h1>

<p align="center"><b>Discover. Design. Plan. Execute.</b><br>A delivery workflow for Claude Code, from the first look at a problem to a staged rollout.</p>

devloop gives you a visual picture of the problem, an RFC where every inferred decision is visible, a plan for the path to live, outcome-only tickets, task plans, an independent self-review, evidence-based QA, a staged rollout and casual status updates. It asks only the questions that change the result and stops for your review at every gate.

## Install

```bash
claude plugin marketplace add roflc0pter/devloop
claude plugin install devloop@devloop
```

Then start with `/devloop:setup-profile`, and `/devloop:plan` with a brief, a ticket or a challenge.

## What it runs and touches

devloop is Markdown skills plus two agents (a read-only reviewer and a fixer that never merges). It ships no MCP servers, no hooks and no scripts of its own, and sends no data anywhere. It works through the tools you already have connected, such as your code host CLI or tracker, under the limits your profile sets: per environment and per action, `auto`, `ask` or `never`. Your profile lives on your machine at `~/.config/devloop/profile.yml` and never stores secret values, only where a secret lives. Pages it publishes may load the mermaid library from cdnjs to draw diagrams.

Full documentation: https://github.com/roflc0pter/devloop
