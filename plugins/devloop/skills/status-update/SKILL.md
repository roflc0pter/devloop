---
name: status-update
description: Drafts a short, casual status update for an epic from real progress (tickets moved, PRs merged, QA verdicts, rollout stage, open blockers) and posts it to the epic's channel when the user allows. Not a sprint review. Use when the user asks for a status update, an update for the channel, "where are we", or on the plan's status rhythm.
argument-hint: "<epic link or name>"
---

# Status update

Goal: a few lines people actually read, built from facts.

Read first: [principles.md](../../foundation/principles.md), the execution plan, and the profile's `communication` and `actions.post-to-chat`.

## 1. Collect facts

From the capabilities, not from memory:

- Tickets per part of the plan and their state (`tracker`).
- PRs merged and open since the last update (`code-host`).
- QA verdicts and open findings.
- Rollout step and its last signals.
- Open blockers, and who they wait on.

Find the last update in the epic channel so this one only covers what changed.

## 2. Write

A few lines, in this order: where we are, what moved, blockers named as blockers with who they wait on, what's next.

> Contracts are in, so web and mobile have started. Backend is about halfway; search filters merged this week. One open question for the payments team about refund events, waiting on their reply. Next: first test-environment rollout early next week.

- Casual, plain language. No ticket dumps, no IDs unless the channel's habit is to use them; link instead.
- When a milestone or stage completes, one extra line on what it delivered.

## 3. Post

Follows `actions.post-to-chat`, `ask` when unset: show the draft and post it to the epic channel recorded in the plan after a yes. With `draft-only`, `never` or no `chat` capability, hand it to the user to post.

## Rules

- Never report something as done that the facts don't show as done.
- If a fact couldn't be read (no access, capability missing), say which part is unverified rather than guessing.
