---
name: plan-execution
description: Turns an approved RFC or solution design into the path to live, written as a living document the team keeps up to date. A TL;DR that works as the pitch, a change map showing what changes where in the system, who owns it and in which part, the parts as an index of real work, design rules, ownership, open questions with owners, and scope with its history. Its shape fits the work. Use after a design is approved, when the user asks for an execution plan, delivery plan, milestones, rollout plan, "how do we split this up" or "how do I explain the plan to the team". Not for writing full tickets, and not for small one-person work, which goes to plan-task.
argument-hint: "<link to the approved RFC>"
---

# Plan the execution

Goal: the single source of truth for how the agreed solution becomes live. Anyone who opens it sees in a minute what changes where, in which order, who owns what and what is still open, and it stays true because the team keeps it up to date.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), the template [execution-plan.md](../../templates/execution-plan.md), and the profile's `release`, `flags`, `communication`, `actions`.

## 1. Read the design

Read the published RFC itself, not a summary. If the RFC isn't approved yet, say so and ask whether to continue anyway. Small one-person work doesn't need this skill: suggest `plan-task` instead.

## 2. Choose the shape

Pick the shape the work needs, not a fixed one.

| The work | Shape |
|---|---|
| A few people, a few weeks | A short ordered set of parts |
| Steps with gates (a migration, a sign-off, a backfill) | Parts that end in a gate with its check |
| Several people or teams at once | Parallel parts. The usual unblocker comes first: contracts (type, API, interface and event extensions with no behaviour change), so every part after it can start at once |
| Long enough that people need to see progress | Milestones, each holding whichever of the above fits |

Every part has a goal and a one-line "done when".

## 3. Map the change

Build the change map, the centre of the page: where in the system each change lands, who owns it and in which part it happens.

- A column per system or owner, each with a one-line boundary statement: what this work does not touch there.
- A card per component that changes: its name, a subtitle (new or existing, owner, where it lives), the part it belongs to, and two to five bullets on what changes.
- Cards coloured by part, with a legend. Spikes, rollout and cross-cutting work get their own rows. Arrows only where they say something.

## 4. Write the parts

Each part: a heading with its dependency note ("only gate", "in parallel"), done-when in one line, then a numbered list of the work: type (spike, task, story), title, one line of outcome. Rollout is the last part, timed against each repo's cycle in `release`: server first and dark, then clients that can read the new shape, then flags on (internal, a percentage, everyone), and a cleanup once old clients are below the support floor. Each rollout item names its precondition, what to watch and the rollback.

## 5. Rules, owners, scope

- **Design rules:** the binding constraints every engineer follows while building (from the RFC's decisions).
- **Ownership:** who owns which area or system. For cross-team work, the channel (look for an existing epic channel first; creating one follows `actions.create-channel`), sign-off gates and sync points only where a gate needs one. Status updates follow `communication.status_cadence`.
- **Open questions:** each with an owner.
- **Scope:** in, out, and changes with the date and the decision that caused them. Work deliberately left out of this effort goes under follow-ups.

## 6. The TL;DR

Write it last and put it first: the problem in two sentences, one line per part, and one line on what users see at each point (for example: parts 1 and 2 change no behaviour, part 3 wires it with the old default, part 4 turns it on). It is the pitch.

## 7. Publish as a living document

Name it `<topic>_execution-plan`. When the profile has a `docs` capability, write it there so the team keeps it up to date; otherwise publish a page and update it in place (see the agent adapter). Link it from the RFC and stop for review. The user reviews the shape, the change map, the order and the work titles. When they approve the titles, offer `write-tickets`; once tickets exist, their titles in the plan become links.

## Rules

- Anything the finish line needs is in a part, never in "nice to have".
- No scaffolding for its own sake: no bootstrap, contracts or cleanup part unless the work really has it.
- Don't write tickets here. Titles only until the user approves the cut.
- Cancelled work stays visible on the change map, struck through, with the reason.
