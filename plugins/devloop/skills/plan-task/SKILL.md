---
name: plan-task
description: The plan for one ticket, task or coding challenge, published as a page before any code. It shows what changes for whom, the system before and after as diagrams, the new flow, the path in order with switch, rollback and status per step, the side effects and how each is handled, done-when per acceptance criterion with its QA, the decisions, and what is out of scope. Scans the code and runs a quick migration check first. Use when the user picks up a ticket, asks how to implement something, wants a plan before coding, or chose the task path for a challenge.
argument-hint: "<ticket link or task description>"
---

# Plan a task

Goal: a page that shows what changes for whom, how the system looks before and after, and how we get there safely, so the engineer can start and a reviewer can follow. File-level implementation detail stays in the local plan file and the PRs.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), [transition-scan.md](../../foundation/transition-scan.md), the template [task-plan.md](../../templates/task-plan.md), the profile's `preferences` and `review.rubric`.

## 1. Understand the ask

- Read the ticket's context, goal and ACs, the RFC section it links, and the picture if there is one, with the answers to its open points (saved on the page or given in the chat, see the agent adapter; a preselected recommendation is not an answer).
- Read the situation (planning.md). For a challenge it sets the quality bar and the time budget.
- Build the criteria table now (principles.md, "Done means verified"), with every row `open`. On the page it becomes "Done when".

## 2. Transition scan

Quick version: is the code this touches mid-move? Build on the target side.

## 3. Read the code

- Find where the change lands, and everything else that calls or reads what will change.
- Follow the repo's own conventions (agent instruction files, decision records, existing patterns). They override defaults.
- Sketch the system before and after from what you read; it feeds the diagrams.
- Note side effects on other paths now; they become rows in the side-effects table and checks in "Done when".

## 4. Decide

Use the default order from planning.md. Open design, product, dependency and scope points go on the page as choices ([choices.md](../../templates/choices.md)), the recommended option first (see the agent adapter): for a challenge, typically the stack, the structure and conventions, the test strategy and the simplifications. Small calls are decided and shown with their reason and the alternative. Endpoint shapes, libraries, validation and wiring are decided here too, but they live in the decisions only when they matter to a reader; otherwise in the local plan file and the PR.

## 5. The page

Follow the template, name the page `<topic>_task-plan` and publish it through the `publish` capability, from the start; open decisions are choices, published so their answers are kept (see the agent adapter). In this order:

1. **Outcome:** one or two sentences on what changes for whom, plus links (ticket, picture, related pages).
2. **Use cases:** named after what someone does or sees.
3. **Acceptance criteria:** each with how it is met.
4. **Before and after:** the system or topology as diagrams.
5. **The new flow:** a sequence diagram of the most important path afterwards.
6. **What must stay the same:** only when something is replaced (a migration, a rewire).
7. **The path in order:** compact steps, each with its switch, rollback and status. For a timed task, each step carries its timebox; the first step is setup with the conventions and decision records, and each step ends in a commit.
8. **Side effects and risks:** effect, why it matters to a user or operator, how it is handled. The most valued section.
9. **Done when:** acceptance criterion, the step that meets it, the QA on the test environment, status.
10. **Decisions:** the ones taken, with their reason; open ones as choices the user answers on the page.
11. **Out of scope.**

Hand back as the adapter describes: how many choices wait, never the questions themselves, and the user reads the page first. Then wait for "go", the answers, or adjustments.

## 6. Then

On "go", implement. Keep the page current: each step's status and PR link as it lands, "Done when" filled with evidence. When everything is done, suggest the delivery path: open the PR (see [the agent adapter](../../adapters/claude-code.md)), then `self-review` before asking peers.

## Rules

- Diagrams are never detail. Cut prose about functions and line numbers before cutting a diagram.
- No file-level implementation on the page: file names, classes and method signatures live in the local plan file and the PR.
- Size like the picture: at the bottom the reader thinks "I hope that's all", and it is.
