# Template: RFC

The solution design. Built on [page-shell.html](page-shell.html). If the profile's `docs` capability points to the user's own RFC template, use that template's sections instead and keep the rules below.

Section numbers are stable so others can cite "§03". A section with nothing to say keeps its heading and one line.

| # | Section | Content |
|---|---|---|
| | Metadata | Status (DRAFT, APPROVED), authors, date, affected teams, reviewers, links to the picture, epic, execution plan, revisions |
| | How this RFC was made | Optional, one strip: intake, triage result, transition note, defaults used |
| 01 | Executive summary | Three to five sentences: the decision, who owns what, how it rolls out |
| 02 | Context and motivation | Short. Point to the picture for personas, journeys and the domain model rather than restating them. Goals and non-goals |
| 03 | Proposal | Use cases first. Key decisions as rows: ID, decision, chip (from you / inferred), why, alternative. Architecture diagram. Flow diagrams. Data and contract changes as diagrams or one table |
| 04 | Who it affects | One row per team or user group: what changes for them, which contracts they consume |
| 05 | Alternatives considered | One row each: the alternative, why not |
| 06 | Risks, side effects and rollout | Table: risk or side effect, why it matters, how it is handled. Compatibility strategy. Which flags exist. Rollout in one paragraph; the execution plan details it |
| 07 | Open questions | Numbered. Each says what it blocks. Resolved ones stay, struck through, with the answer |
| 08 | Approvals | One row per affected team: name, decision, date |
| | References | The picture, source material, code basis |

## Rules

- No implementation detail: no file names, class names, endpoint payloads, library choices below the framework level.
- Every inferred decision shows its reason and its alternative.
- Diagrams are never "detail". Keep and add them.
- One topic per RFC. A topic that belongs elsewhere gets a one-line pointer.
