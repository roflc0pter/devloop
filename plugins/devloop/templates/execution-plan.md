# Template: execution plan

The single source of truth for how an approved design becomes live, named `<topic>_execution-plan`. A document, not a dashboard: headings, bullets and numbered lists. Written into the `docs` capability when there is one, otherwise built on [page-shell.md](page-shell.md) and updated in place.

| Section | Content |
|---|---|
| Purpose and links | One line on what the page is, then links: RFC, picture, tracker epic, flag name |
| TL;DR | The problem in two sentences, one line per part, one line on what users see at each point. This is the pitch |
| Change map | Columns per system or owner, each with a boundary statement. A card per changing component: name, subtitle (new or existing, owner, where it lives), part, two to five bullets. Coloured by part with a legend. Cancelled cards struck through with the reason; placeholders dashed; spikes, rollout and cross-cutting work in their own rows |
| Transition note | Only when the transition scan found something |
| The parts | Per part: heading with the dependency note, done-when in one line, a numbered list of type, title or ticket link, one line of outcome. Rollout is the last part, each item with precondition, what to watch, rollback |
| Design rules | The binding constraints every engineer follows |
| Ownership | Who owns which area. For cross-team work: channel, sign-off gates, sync points only where a gate needs one |
| Open questions | Each with an owner |
| Scope | In, out, and changes with the date and the decision behind them |
| Follow-ups | Work deliberately left out of this effort |
| References | Source material, related pages |

## The change map

Build it as an HTML grid of cards, not as a diagram: a grid lays it out and wraps on narrow screens. One column per system or owner, cards inside, a legend for the part colours, extra rows for spikes and rollout, and for cross-cutting work. Keep each card to a name, a subtitle and at most five bullets.

## Example shapes

Examples, not defaults.

- **A small team's feature:** three or four parts, the last one rollout.
- **A migration:** parts ending in gates (copy, verify, switch reads, switch writes, remove the old path), each gate with its check.
- **A cross-team epic:** contracts so every part after it can start, parts in parallel per team, rollout against each release train, cleanup once the support floor allows.

## Rules

- No facts strip, no pitch box, no cards for steps, no badges outside the change map.
- Titles only before the user approves the cut; ticket links once tickets exist.
- Every part has a one-line done-when.
- Anything required for the finish line is never listed as optional.
- Scope changes keep their date and reason; nothing silently disappears.
