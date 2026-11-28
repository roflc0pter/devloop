---
name: discover
description: Discovery phase. Produces "the picture", a visual overview of what a piece of work is about before any design, with personas, use case diagram, entity-relation diagram, lifecycle states, key journeys, the rules the brief sets, stated assumptions, and only the questions common sense can't settle. Use when the user wants to understand an epic, challenge, brief or problem space first, asks for an overview, ERD, use cases or user journeys, or says "help me understand what this is about". Not for solution design or implementation planning.
argument-hint: "<brief, epic or challenge>"
---

# Discover

Goal: the user understands what they are dealing with, at a glance, and knows which few questions are worth taking to whoever owns the problem. The picture is written for the human, not for the next skill.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), [transition-scan.md](../../foundation/transition-scan.md), the template [picture.md](../../templates/picture.md).

## 1. Gather

- The brief and everything it links to.
- For an existing system: the code that holds the domain (models, schemas, state machines), decision records, recent tickets in the area. Read for meaning, not for implementation.
- Data the user mentioned or that the profile's `data-access` can reach.
- No code or data within reach: draw from the brief and say so as an assumption ("drawn from the brief, not from the code"). Ask for access first only when the picture can't be drawn without it, for example when the brief is about changing behaviour that nobody describes.
- Run the transition scan. If something is mid-move, the picture shows both sides and marks which one is the target.

## 2. Draw

Follow the template. Diagrams carry the page:

- **Use cases** per persona, grouped by area.
- **Entities and relations**. Domain entities, not tables. Split into two diagrams past about 15 entities.
- **States** for every entity with a lifecycle, with the events that move it.
- **Journeys** for the two or three paths that matter most, as sequence diagrams.
- **Where things live** only when systems, ownership or trust boundaries matter.

Then the rules the brief sets, and the assumptions common sense settles.

## 3. Filter the questions

A question survives only if both are true:

1. Common sense gives no clear answer.
2. The answer would change a diagram.

Group survivors as product, technical or security. Each says why it changes the picture. Expect zero to two. A list of ten means the filter wasn't applied; most of those are assumptions.

Never ask how to build something. "Which library validates this?" is not a discovery question.

## 4. Publish

Build the page from [page-shell.html](../../templates/page-shell.html) and publish it through the `publish` capability (see [the agent adapter](../../adapters/claude-code.md)). Check that every diagram parses before publishing, without touching the user's repo (the adapter says how).

Tell the user in a few lines: what the page shows, the questions that survived, and what was assumed. Then stop. The next step is the user's: take questions to the owner, then move on to `plan-epic` or `plan-task`.

## Later

`plan-epic` and `plan-task` read the picture as intake and link it; they don't restate it. When answers come back, update the picture and mark each question answered.
