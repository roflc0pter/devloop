# Template: the picture

The discovery page, named `<topic>_discovery`. Built on [page-shell.md](page-shell.md). Diagrams carry most of the page; draw them as [diagrams.md](diagrams.md) shows.

| Section | Content | Size |
|---|---|---|
| Header | "Discovery · the picture", a heading, one line on what the page is for | 3 lines |
| The ask | The whole ask restated in plain words: what each persona can do, the required capabilities, technical constraints and acceptance criteria. Every line of the brief maps here or to a section below | Complete, never abstract |
| Who uses it | One card per persona: name and what they need | 3 to 6 personas |
| What they do with it | Use case diagram (flowchart: persona circles, use case stadiums, grouped by area) | One diagram |
| The world it works in | Entity-relation diagram(s). Split into two when one gets past about 15 entities | One or two diagrams |
| How things change state | State diagram for every entity with a lifecycle, including end states and unhappy outcomes | One per lifecycle |
| Key journeys | Sequence diagrams for the two or three journeys that matter most | Two or three |
| Where things live | Optional: a boundary diagram when systems, ownership or trust zones matter | One diagram |
| Rules the brief sets | Business rules and constraints found in the input, grouped | Short lists |
| Open points | Grouped by who answers: design decisions, product questions, dependency questions, scope and expectations. Each is a choice on the page ([choices.md](choices.md)): options with the recommended one first and preselected, a sub-line each, a free text field | As many as matter |
| Direction | Task path only: the shape of the solution (stack options, key technical points, simplifications), each as a design decision, a choice like the open points | A short block |
| Assumed | General software practice only, one line each | Short list |
| Words used here | Glossary of domain terms | Only terms a newcomer would trip on |

## Size

The reference length is a page where the reader reaches the bottom thinking "I hope that's all", and it is: the sections above, about six diagrams, a few hundred words. Treat it as the upper bound for one page, and make the content sharper rather than the page shorter.

## Rules

- Diagrams before bullets before text. No wide text tables.
- No solution detail in the picture: no endpoints, tables as implemented or libraries. The task-path direction stays at the level of options and points, not code.
- An entity diagram shows domain entities and relations, not columns. Add a key attribute only when it explains a relation.
- If the input is an existing system, draw what exists and mark what the brief changes.
- A design, product, dependency or scope point is never filed as an assumption, and never shown as plain text with a recommendation: it is a choice the user can click.
- A question that reads like a form field ("what is the max length?") does not belong here.
