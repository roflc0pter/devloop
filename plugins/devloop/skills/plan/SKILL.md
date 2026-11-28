---
name: plan
description: Front door for any new piece of work, whether an epic to lead, a coding challenge, a feature brief or a single ticket. Reads it, answers in a few lines what kind of work it is and where it would start ("this is clearly an epic, I'd draw the picture and then do the solution design"), and on a go hands over to discover, plan-epic or plan-task. Use when the user hands over something new and asks where to begin or how to approach it, says "let's plan this", pastes a brief, challenge or ticket, or hands over a multi-part brief to build when no picture, RFC or plan exists for it yet, before writing any code.
argument-hint: "<brief, ticket link or challenge text>"
---

# Plan

Goal: in a few lines the user knows what they are dealing with and where the work should start, and agrees before anything gets built.

Read first: [planning.md](../../foundation/planning.md), [principles.md](../../foundation/principles.md), and the profile's `preferences.paths`.

## 1. Read the input

Take what the user gave: brief, ticket, challenge text, links. Follow links through the profile's capabilities (tracker, docs, code-host). Glance at the code if it is in reach, only enough to size the work. Note the quality bar if the input implies one.

## 2. Size it

| Signal | Kind | Where it starts |
|---|---|---|
| Several stages, teams, repos or a rollout across clients | Epic | Full picture (`discover`), then the solution design (`plan-epic`), then the path to live (`plan-execution`) |
| A coding challenge or a feature one person can deliver | Task | Compact picture (`discover`), then a task plan (`plan-task`) |
| A single ticket in a known codebase | Task | Task plan (`plan-task`); a small picture first only if the domain is new to the user |
| A trivial change | Just do it | Say so; no devloop skill needed |

When it could go either way, check `preferences.paths` first. Without an entry, pick one and say why.

## 3. Answer in a few lines, then stop

Lead with the verdict, give the reason in one sentence, name where you would start, and ask for a go:

> **Epic.** Three teams, a mobile release train and a migration in flight. I'd start with the picture to get everyone on the same page, then the solution design. Go?

> **Task.** One person, 90 minutes, nothing to roll out. I'd draw a compact picture so the rules are clear, then a plan where stopping at any point leaves something that works. Go?

No questionnaire. Ask nothing else here unless the answer would flip the verdict; that is at most one question, with your guess. Don't list the brief's open points or rules in the verdict: finding and filtering those is the picture's job. Offer to remember the choice under `preferences.paths` when it was a close call.

Skip the verdict when the user already named the stage ("write the RFC", "plan this ticket"): go straight to that skill.

## 4. Hand over

On a go, or on a different path the user picks, run that path's first skill. Each skill stops for the user's review on its own; don't skip those stops to "save time".

## Rules

- Every devloop skill stays callable directly. `plan` never blocks someone who knows where they want to go.
- Don't plan inside `plan`. It sizes and routes; the skills plan.
- No code before the user has said go.
