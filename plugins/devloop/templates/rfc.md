# Template: RFC

The solution design, named `<topic>_rfc`. Built on [page-shell.md](page-shell.md), diagrams as [diagrams.md](diagrams.md) shows. If the profile's `docs` capability points to the user's own RFC template, use that template's sections instead and keep the rules below.

Section numbers are stable so others can cite "§03". A section with nothing to say keeps its heading and one line.

| # | Section | Content |
|---|---|---|
| | Metadata | Status (DRAFT, APPROVED), authors, date, affected teams, reviewers, links to the picture, epic, execution plan, revisions |
| | How this RFC was made | Optional, one strip: intake, triage result, transition note, defaults used |
| 01 | Executive summary | Three to five sentences that lead with the task: what gets built, for whom and what counts as done. Then the approach in one or two sentences, who owns what, how it rolls out. Technical detail belongs in the decisions |
| 02 | Context and motivation | Short. Say where things are: "personas, journeys and the domain model: see the picture", with a link. Goals and non-goals |
| 03 | Proposal | Use cases first. Key decisions as rows: ID, decision, chip (from you / inferred), why, alternative. Decisions that shape the design were put to the user as choices first; only small ones are inferred. Architecture diagram. Flow diagrams. Data and contract changes as diagrams or one table |
| 04 | Who it affects | One row per team or user group: what changes for them, which contracts they consume |
| 05 | Alternatives considered | One row each: the alternative, why not |
| 06 | Risks, side effects and rollout | Table: risk or side effect, why it matters, how it is handled. Compatibility strategy. Which flags exist. Rollout in one paragraph; the execution plan details it |
| 07 | Open questions | Numbered. Each says what it blocks. Open ones are choices ([choices.md](choices.md)) the user answers on the page. Resolved ones stay, struck through, with the answer |
| 08 | Approvals | One row per affected team: name, decision, date |
| | References | The picture, source material, code basis |

## Rules

- No implementation detail: no file names, class names, endpoint payloads, library choices below the framework level.
- Every inferred decision shows its reason and its alternative.
- Diagrams are never "detail". Keep and add them.
- One topic per RFC. A topic that belongs elsewhere gets a one-line pointer.
