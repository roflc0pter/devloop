# Template: execution plan

How an approved design gets built and released. Built on [page-shell.html](page-shell.html). Organised by goals, not tickets.

| Section | Content |
|---|---|
| Header | Status, links to the RFC and the picture, a strip of facts (milestones, lanes, proposed tickets, what the finish line is) |
| Transition note | Only when the transition scan found something |
| The path | One flowchart: milestones, lanes, dependencies. Caption names the unblocker and any cross-lane dependency |
| Milestones | One block each: goal, done when, proposed ticket titles. Lanes as a grid inside the implementation milestone |
| Rollout | Table: step, what ships, when (against which release cycle), precondition, what to watch, rollback. Then compatibility notes |
| Communication | Who is involved per milestone, sign-off gates, sync points only where they earn their place, channels, status rhythm. Scaled to the epic: a solo project gets a few lines |
| Scope | In this delivery, and planned after it |
| Your review | What to check, and what happens after approval |

## Default milestone shape

Drop any milestone the epic doesn't need.

1. **Bootstrap** (often skipped): migrations, preparation, setup.
2. **Contracts**: API, type, interface and event extensions with no behaviour change. Exit: every lane can start.
3. **Implementation**: parallel lanes, each with a goal.
4. **Rollout**: flag stages, environments, preconditions per step.
5. **Cleanup**: remove flags and old paths once the support floor allows.

## Rules

- Ticket titles only. Never full tickets here; the user reviews the cut first.
- Each milestone has an observable "done when".
- A milestone or item that is required for the finish line is never listed as optional.
