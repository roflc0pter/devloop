---
name: discover
description: Discovery phase. Produces "the picture", a visual overview of what a piece of work is about before any design. It restates the whole ask concretely, draws personas, use cases, entities, lifecycles and key journeys, lists the rules the brief sets, and puts every open design, product, dependency or scope point to the user as a choice with a recommended option. On the task path it ends with a direction for the solution. Use when the user wants to understand an epic, challenge, brief or problem space first, asks for an overview, ERD, use cases or user journeys, or says "help me understand what this is about". Not for solution design or implementation planning.
argument-hint: "<brief, epic or challenge>"
---

# Discover

Goal: the user understands what they are dealing with, at a glance, and knows which open points to settle and with whom. The picture is written for the human, not for the next skill.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), [transition-scan.md](../../foundation/transition-scan.md), the templates [picture.md](../../templates/picture.md) and [choices.md](../../templates/choices.md).

## 1. Gather

- The brief and everything it links to.
- The team's vocabulary ([vocabulary.md](../../foundation/vocabulary.md)). Personas, entities, states and events on the picture carry its terms.
- Read the situation (planning.md): a challenge, a tracker ticket, an epic, a spike. It sets what you may assume and the quality bar.
- For an existing system: the code that holds the domain (models, schemas, state machines), decision records, recent tickets in the area. Read for meaning, not for implementation.
- Data the user mentioned or that the profile's `data-access` can reach.
- No code or data within reach: draw from the brief and say so as an assumption ("drawn from the brief, not from the code"). Ask for access first only when the picture can't be drawn without it.
- Run the transition scan. If something is mid-move, the picture shows both sides and marks which one is the target.

## 2. Restate the whole ask

The page opens with the ask in plain words, complete and concrete: what each persona can do, the capabilities required, the technical constraints, and the acceptance criteria. Untangle rules from use cases where the brief mixes them. Every line of the brief maps to something on the page. Reading only this opening should explain the task; abstract framing that leaves out part of the scope is not enough.

## 3. Draw

Follow the template. Diagrams carry the page:

- **Use cases** per persona, grouped by area.
- **Entities and relations.** Domain entities, not tables. Split into two diagrams past about 15 entities.
- **States** for every entity with a lifecycle, with the events that move it. Think every lifecycle through: for each state, especially end states and unhappy outcomes, what can happen next? A missing transition becomes an open point.
- **Journeys** for the two or three paths that matter most, as sequence diagrams.
- **Where things live** only when systems, ownership or trust boundaries matter.

A concept the picture needs that has no term yet gets the word the team already uses for it; if nobody names it, it becomes a proposed term among the open points.

Then the rules the brief sets. Follow the domain's conventions; when the brief seems to conflict with them, raise it as an open point instead of inventing a reading.

Size: the page as it is, not shorter. At the bottom the reader should think "I hope that's all", and it is. Make the content sharper rather than the page smaller.

## 4. Open points as choices

Sort every open point by who answers it (planning.md, "Open points"): design decisions, product questions, dependency questions, scope and expectations. Bring the domain's own open decisions too: the product questions practitioners in that domain always settle and the brief leaves open.

Each one becomes a choice on the page ([choices.md](../../templates/choices.md)): a few options, the recommended one first and preselected, each with a short title and a sub-line of context, plus a free text field. Never plain text with "Recommended:" in front. Only general software practice that changes neither design nor behaviour stays a one-line assumption.

Never ask how to build something at this stage. "Which library validates this?" is not a discovery question.

## 5. Direction, on the task path

When the work goes down the task path (no RFC follows), the picture ends with a direction: the shape of the solution, without implementation detail. Stack options, the key technical points the brief implies (for example how something expires, how access is separated), and the simplifications worth making for the quality bar. Each direction choice is a design decision for the engineer, asked like the others.

## 6. Publish and ask

Build the page from [page-shell.md](../../templates/page-shell.md), name it `<topic>_discovery`, and publish it through the `publish` capability (see [the agent adapter](../../adapters/claude-code.md)). Check that every diagram parses, without touching the user's repo (the adapter says how).

The user reads the page before anything is asked. Tell them in a few lines what it shows and how many choices wait, without listing the questions, and offer the two ways back the adapter describes: answer on the page, or have the questions asked in the chat once they've read it. Then stop. The next step is the user's: answer, or take questions to the owner, then move on to `plan-epic` or `plan-task`.

## Later

`plan-epic` and `plan-task` read the picture and the answers to its open points as intake and link them; they don't restate them. When answers come back, update the picture and mark each point answered.
