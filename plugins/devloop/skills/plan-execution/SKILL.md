---
name: plan-execution
description: Turns an approved RFC or solution design into the path to live, a visual plan the engineer can use to show, explain and pitch how the agreed solution comes true. Its shape fits the work (a short ordered path, stages with gates, parallel lanes, or milestones for long work), with a rollout against each repo's release cycle, communication scaled to who is involved, and proposed ticket titles. Use after a design is approved, when the user asks for an execution plan, delivery plan, milestones, rollout plan, "how do we split this up" or "how do I explain the plan to the team". Not for writing full tickets.
argument-hint: "<link to the approved RFC>"
---

# Plan the execution

Goal: the path from the agreed solution to it being live, told so the engineer can show it, explain it and pitch it to the team, a lead or anyone who has to agree. Everyone sees the order, what can run at the same time, how it reaches users and who needs to know what. Tickets come later, as titles only here.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), the template [execution-plan.md](../../templates/execution-plan.md), and the profile's `release`, `flags`, `communication`, `actions`.

## 1. Read the design

Read the published RFC itself, not a summary. If the RFC isn't approved yet, say so and ask whether to continue anyway.

## 2. Choose the shape

Pick the shape the work needs, not a fixed one. Structure that carries no information is noise.

| The work | Shape |
|---|---|
| One person, a few days to a few weeks | A short ordered path: steps, each with what it delivers |
| Steps with gates (a migration, a sign-off, a data backfill) | Stages, each ending in a gate with its check |
| Several people or teams at once | Parallel lanes. The usual unblocker comes first: contracts (type, API, interface and event extensions with no behaviour change), so every lane can start at once |
| Long enough that people need to see progress | Milestones with goals, each holding whichever of the above fits inside it |

Mix them when it helps: milestones that each contain lanes, or a path with one gate. Every step, stage, lane or milestone has a goal and an observable "done when".

Under a tight quality bar (an exercise, a prototype), order by "what's left if we stop here".

## 3. Draw the path and write the pitch

The diagram is the centre of the page: where we start, what unblocks what, what runs side by side, where the gates are and when users see it. Name every cross-lane dependency in its caption.

Then the pitch: three to five plain sentences the engineer could say in a meeting. The approach in one line, why this order, the riskiest part and how the plan handles it, and when users notice something.

## 4. Rollout plan

Build the table from the RFC's compatibility strategy and flags, timed against each repo's cycle in `release`:

- Server first, dark. Then clients that can read the new shape, timed to their release train. Then flags on, internal users first, then a percentage, then everyone.
- For each step: precondition, what to watch (from `observability`), rollback.
- A cleanup step removes flags and old paths once old client versions are below the support floor. Leave it out when there are none.

## 5. Communication

Scale it to the epic. A solo project gets a few lines.

- **Channel:** look for an existing epic channel (link on the epic ticket, then a chat search for the epic key or name). Found: use it and read its recent history. No `chat` capability: ask the user for the channel and hand every post below to them as a draft. Not found: propose one using `communication.epic_channel.naming`, with members from the teams involved. Creating a channel follows `actions.create-channel`, `ask` by default. Draft the kickoff post: what, the RFC link, the path, who's involved, where questions go. Record the channel in the plan, and on the epic ticket following `actions.post-to-tracker` (with `draft-only` or `never`, give the user the line to add).
- **Who per part of the path:** owners, reviewers of contracts, people who only need to know.
- **Sign-off gates:** for example "contracts need mobile's sign-off before their lane starts". Gates sit in the plan, not in footnotes.
- **Sync points:** only where a gate or a live dependency needs one. No default meeting cadence.
- **Status rhythm:** from `communication.status_cadence`, plus one when a milestone or stage completes. `status-update` produces them.

## 6. Ticket titles

A short list of titles per step, stage, lane or milestone; a flat list for a small path. No content, no estimates, no priority.

## 7. Publish and review

Publish through the `publish` capability, link it from the RFC, and stop for review. The user reviews the shape, the order, the rollout, the pitch and the ticket cut. When they approve the titles, offer `write-tickets`.

## Rules

- Anything the finish line needs is on the path, never in "nice to have".
- No scaffolding for its own sake: a two-week task gets no bootstrap, contracts or cleanup milestone unless it really has that work.
- Don't write tickets here, however tempting.
