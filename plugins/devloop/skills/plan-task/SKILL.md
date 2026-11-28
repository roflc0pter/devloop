---
name: plan-task
description: Engineer-level plan for one ticket, task or coding challenge. Scans the code, runs a quick migration check, then produces the implementation approach, steps, test plan and flag or rollout notes on one screen. This is the stage where implementation detail belongs. Use when the user picks up a ticket, asks how to implement something, wants a plan before coding, or chose the task path for a challenge.
argument-hint: "<ticket link or task description>"
---

# Plan a task

Goal: one screen that lets the engineer start building with confidence. This is where endpoint shapes, libraries, validation and wiring are decided.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), [transition-scan.md](../../foundation/transition-scan.md), the profile's `preferences` and `review.rubric`.

## 1. Understand the ask

- Read the ticket's context, goal and ACs, the RFC section it links, and the picture if there is one.
- Build the criteria table now (principles.md, "Done means verified"), with every row `open`. It is the checklist for the whole task.

## 2. Transition scan

Quick version: is the code this touches mid-move? Build on the target side.

## 3. Read the code

- Find where the change lands, and everything else that calls or reads what will change.
- Follow the repo's own conventions (agent instruction files, decision records, existing patterns). They override defaults.
- Note side effects on other paths now; they become tests.

## 4. Decide

Use the default order from planning.md. For a coding challenge with no constraints given, choose by the whole job, not by app size: a framework that covers validation, auth and wiring out of the box often beats a minimal one under time pressure.

Questions follow the triage test. Most things at this stage are decidable from the code; ask only what the code and the ticket can't answer.

## 5. The plan

One screen, in this order:

1. **Approach:** two or three lines.
2. **Steps:** short, ordered, each one buildable and testable on its own.
3. **Tests:** what proves each AC, and what proves the side-effect paths still work.
4. **Flags and rollout:** where the flag check sits, how the old path keeps working, older clients if relevant.
5. **Risks:** only real ones.

Show it in chat, or publish it when the user prefers pages. Then wait for "go" or adjustments.

## 6. Then

On "go", implement. When done, update the criteria table with evidence, then suggest the delivery path: open the PR (see [the agent adapter](../../adapters/claude-code.md)), then `self-review` before asking peers.
