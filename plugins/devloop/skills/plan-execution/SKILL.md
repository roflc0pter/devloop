---
name: plan-execution
description: Turns an approved RFC or solution design into an execution plan of milestones with goals, parallel lanes, a contracts-first unblocking milestone, a rollout plan against each repo's release cycle, cross-team communication (channels, sign-offs, status rhythm) and proposed ticket titles per milestone. Use after a design is approved, when the user asks for an execution plan, milestones, delivery plan, rollout plan or "how do we split this up". Not for writing full tickets.
argument-hint: "<link to the approved RFC>"
---

# Plan the execution

Goal: everyone can see the order, what can run in parallel, how it reaches users, and who needs to know what. Tickets come later, as titles only here.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), the template [execution-plan.md](../../templates/execution-plan.md), and the profile's `release`, `flags`, `communication`, `actions`.

## 1. Read the design

Read the published RFC itself, not a summary. If the RFC isn't approved yet, say so and ask whether to continue anyway.

## 2. Cut the milestones

Start from the default shape (bootstrap, contracts, implementation lanes, rollout, cleanup) and drop what the epic doesn't need. For each milestone write the goal and an observable "done when".

The contracts milestone is the key move: type, API, interface and event extensions with no behaviour change, so every lane can start at once. Name its exit criterion as "every lane can start".

Under a tight quality bar (an exercise, a prototype), order instead by "what's left if we stop here".

## 3. Lanes

Inside implementation, one lane per stream that can run in parallel (backend, web, mobile, or per module). Each lane has a goal. Name every cross-lane dependency in the diagram caption.

## 4. Rollout plan

Build the table from the RFC's compatibility strategy and flags, timed against each repo's cycle in `release`:

- Server first, dark. Then clients that can read the new shape, timed to their release train. Then flags on, internal users first, then a percentage, then everyone.
- For each step: precondition, what to watch (from `observability`), rollback.
- A cleanup milestone removes flags and old paths once old client versions are below the support floor.

## 5. Communication

Scale it to the epic. A solo project gets a few lines.

- **Channel:** look for an existing epic channel (link on the epic ticket, then a chat search for the epic key or name). Found: use it and read its recent history. No `chat` capability: ask the user for the channel and hand every post below to them as a draft. Not found: propose one using `communication.epic_channel.naming`, with members from the teams involved. Creating a channel follows `actions.create-channel`, `ask` by default. Draft the kickoff post: what, the RFC link, milestones, who's involved, where questions go. Record the channel in the plan, and on the epic ticket following `actions.post-to-tracker` (with `draft-only` or `never`, give the user the line to add).
- **Who per milestone:** owners, reviewers of contracts, people who only need to know.
- **Sign-off gates:** "contracts need mobile's sign-off before their lane starts". Gates sit in the plan, not in footnotes.
- **Sync points:** only where a gate or a live dependency needs one. No default meeting cadence.
- **Status rhythm:** from `communication.status_cadence`, plus one at each milestone boundary. `status-update` produces them.

## 6. Ticket titles

Per milestone, a short list of titles. No content, no estimates, no priority.

## 7. Publish and review

Publish through the `publish` capability, link it from the RFC, and stop for review. The user reviews the order, the lanes, the rollout and the ticket cut. When they approve the titles, offer `write-tickets`.

## Rules

- Anything the finish line needs is in a milestone, never in "nice to have".
- Don't write tickets here, however tempting.
