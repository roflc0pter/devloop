---
name: discover
description: Discovery phase. Produces "the picture", a visual overview of what a piece of work is about before any design, in two halves. The product half restates the whole ask, shows who does what in one use case diagram, the main lifecycle and the rules, and puts the open product and scope points to the user as clickable choices with a recommended option. The technical half shows where it lands today - the transition note, what it touches, the domain model. Use when the user wants to understand an epic, challenge, brief or problem space first, asks for an overview, ERD, use cases or user journeys, or says "help me understand what this is about". Not for solution design or implementation planning.
argument-hint: "<brief, epic or challenge>"
---

# Discover

Goal: the user understands what they are dealing with, at a glance, and knows which open points to settle and with whom. The picture is about the problem, not the solution, and is written for the human, not for the next skill.

Read first: [principles.md](../../foundation/principles.md), [planning.md](../../foundation/planning.md), [transition-scan.md](../../foundation/transition-scan.md), the templates [picture.md](../../templates/picture.md) and [choices.md](../../templates/choices.md).

## 1. Gather

- The brief and everything it links to.
- Read the situation (planning.md): a challenge, a tracker ticket, an epic, a spike. It sets what you may assume and the quality bar.
- For an existing system: the code that holds the domain (models, schemas, state machines), decision records, recent tickets in the area. Read for meaning, not for implementation.
- Data the user mentioned or that the profile's `data-access` can reach.
- No code or data within reach: draw from the brief and say so as an assumption ("drawn from the brief, not from the code"). Ask for access first only when the picture can't be drawn without it.
- Run the transition scan. If something is mid-move, the picture shows both sides and marks which one is the target.

## 2. Restate the whole ask

The page opens with the ask in plain words, complete and concrete: what each persona can do, the capabilities required, constraints as users notice them, and the acceptance criteria. Untangle rules from use cases where the brief mixes them. Every line of the brief maps to something on the page. Reading only this opening should explain the task; abstract framing that leaves out part of the scope is not enough.

## 3. Draw: product first, then the technical view

Follow the template. The product half, in words a product manager uses:

- **Who does what:** one use case diagram with a stick figure per persona (the template has the markup). It replaces separate persona cards and journeys.
- **How it moves:** the lifecycle of the main thing, the states a person would name, including how it ends badly. Think it through: for each state, what can happen next? A missing transition becomes an open point. A second lifecycle only when the reader needs it.
- **Rules** the business sets. Follow the domain's conventions; when the brief seems to conflict with them, raise it as an open point instead of inventing a reading.

Then a divider, and the technical view: the transition note when the scan found something, what the change touches today (for an existing system), the domain model, and a short list of design and dependency points for the design stage.

At most five diagrams on the page. When there is more to say, make the content sharper, not the page longer.

## 4. Open points as choices

Discovery is about the problem, so its open points are product questions and scope and expectations (planning.md, "Open points"). Bring the domain's own open decisions too: the product questions practitioners in that domain always settle and the brief leaves open. Rank them: the ones that shape the solution, the architecture or the current codebase come first. About five to eight; detail questions (an exact threshold, a fee, a label) wait for the stage that needs them.

Each one becomes a choice on the page ([choices.md](../../templates/choices.md)): a few options, the recommended one first and preselected, each with a short title and a sub-line of context, plus a free text field. Never plain text with "Recommended:" in front. Only general software practice that changes neither design nor behaviour stays a one-line assumption.

Design and dependency points are not asked here: list them in the technical view for `plan-epic` or `plan-task`. Never ask how to build something at this stage.

## 5. Publish and ask

Build the page from [page-shell.md](../../templates/page-shell.md), name it `<topic>_discovery`, and publish it through the `publish` capability (see [the agent adapter](../../adapters/claude-code.md)). Check that every diagram parses, without touching the user's repo (the adapter says how).

The user reads the page before anything is asked. Tell them in a few lines what it shows and how many choices wait, and offer the two ways back the adapter describes: answer on the page, or have the questions asked in the chat once they've read it.

Then stop. The next step is the user's: answer, or take questions to the owner, then move on to `plan-epic` or `plan-task`.

## Later

`plan-epic` and `plan-task` read the picture and the decisions as intake and link them; they don't restate them. When answers come back, update the picture and mark each point answered.
