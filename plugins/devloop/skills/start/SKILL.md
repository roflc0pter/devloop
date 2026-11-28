---
name: start
description: Front door for any new piece of work, whether an epic to lead, a coding challenge, a feature brief or a single ticket. Runs discovery at the size the input deserves, then routes to solution design (plan-epic) or task planning (plan-task). Use when the user hands over something new and asks where to begin, says "let's start on this", pastes a brief, challenge or ticket, or asks how to approach a piece of work. Also use when the user hands over a multi-part brief to build and no picture, RFC or plan exists for it yet, before writing any code.
argument-hint: "<brief, ticket link or challenge text>"
---

# Start

Goal: the user understands what they are dealing with, and the work goes down the right path.

Read first: [planning.md](../../foundation/planning.md), [principles.md](../../foundation/principles.md), and the profile's `preferences.paths`.

## 1. Read the input

Take what the user gave: brief, ticket, challenge text, links. Follow links through the profile's capabilities (tracker, docs, code-host). Note the quality bar if the input implies one.

## 2. Size the discovery

| Input | Discovery |
|---|---|
| Epic, new product area, several teams or systems | Full picture with `discover` |
| Coding challenge or feature brief | Compact picture with `discover`: personas, entity diagram, states, one journey |
| Single ticket in a known codebase | Small picture only if the ticket touches a domain the user hasn't worked in; otherwise skip |
| Trivial change | Skip, and say so |

## 3. Draw the picture first

Run `discover` at that size before anything else. The picture doesn't depend on the path, and the user should see something useful before answering any routing question.

## 4. Pick the path, at the picture's review stop

| Signal | Path |
|---|---|
| Several milestones, teams, repos or a rollout across clients | Epic: `plan-epic`, then `plan-execution` |
| One piece of work one person can deliver | Task: `plan-task` |
| Could go either way (a coding challenge, a mid-sized feature) | Check `preferences.paths`. If there is no entry, ask once, after the picture |

The question comes after the picture, never before it, and carries a recommendation:

> This could be planned as an epic (RFC, then a staged plan) or as a task (one plan, then build). I'd treat it as a task: one person, one session, no rollout. Epic or task?

Offer to remember the answer under `preferences.paths` (for example `coding-challenge: task`).

## 5. Hand over

Ask the path question, if one is needed, once the user has reviewed the picture, then run the path's first skill. Each skill stops for the user's review on its own; don't skip those stops to "save time".

## Rules

- Every devloop skill stays callable directly. `start` never blocks someone who knows where they want to go.
- Don't plan inside `start`. It routes; the skills plan.
