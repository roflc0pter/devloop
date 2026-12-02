---
name: plan-epic
description: Solution design for an epic or larger piece of work. Takes context, data and the user's prompt, asks only blocking questions, scans for migrations in flight, researches affected flows and modules, and produces an RFC page with the approach, high-level architecture, diagrams and every inferred decision made visible for review. Use when the user needs a solution design, RFC, architecture proposal or "how should we build this" for an epic, after discovery or instead of it. Not for task-level implementation plans or ticket writing.
argument-hint: "<epic context, link to the picture, constraints>"
---

# Plan an epic

Goal: an RFC the user can review in one sitting, where every decision is either theirs or visibly inferred and easy to flip.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), [transition-scan.md](../../foundation/transition-scan.md), the template [rfc.md](../../templates/rfc.md), and the profile's `preferences`, `release` and `flags`.

## 1. Intake

- The user's prompt, the picture if `discover` ran with the answers to its open points (saved on the page or given in the chat, see the agent adapter; a preselected recommendation is not an answer), linked tickets and docs.
- Check what data is missing that would change the design: repos in scope, database or schema access, analytics, existing decision records, the user's RFC template, deadline or rollout constraints. Missing and design-changing means blocking.

## 2. Open points, then ask once

Sort every open point by who answers it (planning.md, "Open points"): design decisions, product questions, dependency questions, scope and expectations. Put the ones that shape the design to the user as choices, the recommended option first, in one batch before researching: on a `<topic>_decisions` page built from [choices.md](../../templates/choices.md), since the RFC doesn't exist yet. Let the user read it first; they answer on the page or in the chat (see the agent adapter), and research starts once they have. Points that stay open go into the RFC's open questions, as choices again. If nothing shapes the design, say so in one line and continue.

Read the situation first; ask about the quality bar only when it stays unclear and changes the approach.

## 3. Transition scan

Run it. Its note goes at the top of the RFC, and it can change where the work has to happen.

## 4. Research

- Map the flows and modules the epic touches across every repo in scope. For several repos, research them in parallel (see [the agent adapter](../../adapters/claude-code.md)) and keep the synthesis here.
- For each flow: who uses it, what changes, what else reads or writes the same thing.
- Note side effects as you find them. The side-effects table is the most valued part of the RFC.

## 5. Decide

For every open decision, use the default order from planning.md: the user's words, then `preferences`, then best fit with reasoning, then a common default. Write each as a row: ID, decision, chip (`from you` or `inferred`), why, alternative. A decision that shapes the design was asked in step 2; only small calls are inferred.

Decide the compatibility strategy and which flags exist here; the execution plan sequences them later.

New services, modules, events and resources are named with the team's vocabulary ([vocabulary.md](../../foundation/vocabulary.md)); a name it doesn't have yet is a proposed term in the open points.

Stay at this stage's altitude. Endpoint shapes, libraries and validation rules are handed down.

## 6. Write and publish

Follow the template, or the user's own RFC template if the profile points to one. Name the page `<topic>_rfc`. Link the picture instead of restating it. Use diagrams for architecture, flows and data changes. Check every diagram parses, without touching the user's repo (see the agent adapter). Publish through the `publish` capability; open questions are choices, published so their answers are kept (see the agent adapter).

## 7. Review loop

Stop and ask for review, after the user has read the page. The user comments in chat or on the page, and answers the open questions there or in the chat; read the saved answers and comments when they say so (see the agent adapter). For each comment: change the RFC, record the answer, and keep resolved questions visible but struck through. Re-publish to the same place.

When the user approves, set status to APPROVED, fill the approvals table with the date, and offer `plan-execution`.

## Rules

- No tickets, no milestones, no order of work in the RFC. That is `plan-execution`.
- Never present an inferred decision as the user's.
- A required item that is unresolved stays an open question that blocks approval, never a footnote.
