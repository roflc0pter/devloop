# Template: execution plan

The path from an approved design to live, as a page the engineer can show and pitch. Built on [page-shell.html](page-shell.html). Organised by goals, not tickets.

| Section | Content |
|---|---|
| Header | Status, links to the RFC and the picture, a strip of facts (the shape, its size, proposed tickets, what the finish line is) |
| The pitch | Three to five sentences: the approach, why this order, the riskiest part and how it is handled, when users notice |
| Transition note | Only when the transition scan found something |
| The path | One diagram in the shape the work needs: steps, stages, lanes or milestones, with dependencies and gates. Caption names the unblocker and any cross-lane dependency |
| The parts | One block per step, stage, lane or milestone: goal, done when, proposed ticket titles. A short path can be a single list |
| Rollout | Table: step, what ships, when (against which release cycle), precondition, what to watch, rollback. Then compatibility notes |
| Communication | Who is involved in each part, sign-off gates, sync points only where they earn their place, channels, status rhythm. Scaled to the epic: a solo project gets a few lines |
| Scope | In this delivery, and planned after it |
| Your review | What to check, and what happens after approval |

## Example shapes

Examples, not defaults. Use what the work needs.

- **A one-person feature:** three to six steps, then the rollout. No milestones.
- **A migration:** stages ending in gates (copy, verify, switch reads, switch writes, remove the old path), each gate with its check.
- **A cross-team epic:** bootstrap if needed, contracts so every lane can start, parallel lanes, rollout against each release train, cleanup once the support floor allows.

## Rules

- Ticket titles only. Never full tickets here; the user reviews the cut first.
- Each part of the path has an observable "done when".
- Anything required for the finish line is never listed as optional.
