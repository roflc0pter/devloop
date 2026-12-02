---
name: write-tickets
description: Writes draft tickets from approved ticket titles in an execution plan, each with Context, Goal and observable Acceptance Criteria in short natural language and no implementation detail, ready for the team to refine and prioritise. Creates them in the user's tracker when allowed, or hands them over as Markdown. Use when the user approves a ticket cut, asks to create or draft tickets, stories or issues from a plan, or wants a single ticket written in the outcome-only style.
argument-hint: "<link to the execution plan, or a title to write>"
---

# Write tickets

Goal: drafts the team can refine in minutes. Every AC is something QA can check.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), the template [ticket.md](../../templates/ticket.md), the profile's `capabilities.tracker` and `actions.post-to-tracker`.

## 1. Source

- Read the execution plan and take the approved titles. Titles that weren't approved stay out.
- Read the RFC sections each title belongs to, so the context is right.
- If the tracker has its own ticket template (read it live when the tracker allows), fill that template and keep the rules from ticket.md.

## 2. Write each draft

- **Context:** two to four lines. Why, what it belongs to, links to the RFC section and the part of the plan it belongs to.
- **Goal:** one sentence.
- **Acceptance criteria:** observable behaviour, one per line. Include the flag-off AC when a flag is involved, and a compatibility AC when older clients matter.
- **Technical notes:** only when there is a constraint the engineer can't discover alone.

Titles and text use the team's vocabulary ([vocabulary.md](../../foundation/vocabulary.md)), also when the plan's title used another word.

No file names, functions, libraries or payload shapes. If you catch yourself writing one, it belongs in `plan-task`.

Cleanup tickets from the plan's cleanup step are written too, so they exist from day one.

## 3. Show, then create

Show all drafts at once, compactly. Then follow `actions.post-to-tracker`, `ask` when unset:

- `auto`: create them, link each to the epic and its part of the plan (as the tracker models it), and list the created keys as links.
- `ask`: name the tracker and project they will go to, and create them only after a yes to creating them. Approving the drafts is not that yes.
- `draft-only`, `never`, or no tracker capability: hand them over as Markdown and say which of these applied.

Never set priority, estimate, sprint or assignee. Mark them as drafts for refinement where the tracker allows a status or label for it.

## Editing an existing ticket

Keep what the author wrote unless it breaks the rules above. Show before and after, then write under the same `actions.post-to-tracker` policy.
