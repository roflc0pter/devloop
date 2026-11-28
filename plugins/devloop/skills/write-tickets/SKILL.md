---
name: write-tickets
description: Writes draft tickets from approved ticket titles in an execution plan, each with Context, Goal and observable Acceptance Criteria in short natural language and no implementation detail, ready for the team to refine and prioritise. Creates them in the user's tracker when allowed, or hands them over as Markdown. Use when the user approves a ticket cut, asks to create or draft tickets, stories or issues from a plan, or wants a single ticket written in the outcome-only style.
argument-hint: "<link to the execution plan, or a title to write>"
---

# Write tickets

Goal: drafts the team can refine in minutes. Every AC is something QA can check.

Read first: [principles.md](../../foundation/principles.md), the template [ticket.md](../../templates/ticket.md), the profile's `capabilities.tracker` and `actions.post-to-tracker`.

## 1. Source

- Read the execution plan and take the approved titles. Titles that weren't approved stay out.
- Read the RFC sections each title belongs to, so the context is right.
- If the tracker has its own ticket template (read it live when the tracker allows), fill that template and keep the rules from ticket.md.

## 2. Write each draft

- **Context:** two to four lines. Why, what it belongs to, links to the RFC section and the milestone.
- **Goal:** one sentence.
- **Acceptance criteria:** observable behaviour, one per line. Include the flag-off AC when a flag is involved, and a compatibility AC when older clients matter.
- **Technical notes:** only when there is a constraint the engineer can't discover alone.

No file names, functions, libraries or payload shapes. If you catch yourself writing one, it belongs in `plan-task`.

Cleanup tickets from the plan's cleanup milestone are written too, so they exist from day one.

## 3. Show, then create

Show all drafts at once, compactly. After the user's go:

- `post-to-tracker: auto` or a yes: create them, link each to the epic and the milestone (as the tracker models it), and list the created keys as links.
- No tracker capability: hand them over as Markdown.

Never set priority, estimate, sprint or assignee. Mark them as drafts for refinement where the tracker allows a status or label for it.

## Editing an existing ticket

Keep what the author wrote unless it breaks the rules above. Show before and after, then write.
