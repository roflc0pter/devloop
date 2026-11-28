# Template: the picture

The discovery page. Built on [page-shell.html](page-shell.html). Diagrams carry most of the page.

| Section | Content | Size |
|---|---|---|
| Header | "Discovery · the picture", a heading, one line on what the page is for | 3 lines |
| Frame | Three cards: Problem, Wanted, Must not | One sentence each |
| Who uses it | One card per persona: name and what they need | 3 to 6 personas |
| What they do with it | Use case diagram (flowchart: persona circles, use case stadiums, grouped by area) | One diagram |
| The world it works in | Entity-relation diagram(s). Split into two when one gets past about 15 entities | One or two diagrams |
| How things change state | State diagram for every entity with a lifecycle | One per lifecycle |
| Key journeys | Sequence diagrams for the two or three journeys that matter most | Two or three |
| Where things live | Optional: a boundary diagram when systems, ownership or trust zones matter | One diagram |
| Rules the brief sets | Business rules and constraints found in the input, grouped | Short lists |
| Assumed, unless you say otherwise | What common sense settled | Short list |
| Questions | Only what common sense can't settle AND would change a diagram. Each: type (product, technical, security), the question, why it changes the picture | Zero to two, rarely more |
| Words used here | Glossary of domain terms | Only terms a newcomer would trip on |

## Rules

- No solution in the picture: no frameworks, endpoints, tables-as-implemented, libraries.
- An entity diagram shows domain entities and relations, not columns. Add a key attribute only when it explains a relation.
- If the input is an existing system, draw what exists and mark what the brief changes.
- A question that reads like a form field ("what is the max length?") does not belong here.
