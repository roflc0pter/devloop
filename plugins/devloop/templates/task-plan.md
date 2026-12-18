# Template: task plan

The plan for one ticket or task, named `<topic>_task-plan`. Built on [page-shell.md](page-shell.md). One reading column; diagrams and tables may run wider. Diagrams as [diagrams.md](diagrams.md) shows.

| Section | Content |
|---|---|
| Header | "Plan · <ticket or topic> · <date>", a heading that names the outcome, one or two sentences on what changes for whom, links to the ticket, the picture and related pages |
| Use cases | One short block per use case, titled with what someone does or sees |
| Acceptance criteria | One row per AC: the criterion, how it is met |
| Before and after | Two diagrams side by side, or before and after in one: the system, topology or data as it is and as it will be. A small table of the gaps the change closes, when that helps |
| The new flow | A sequence diagram of the most important path after the change |
| What must stay the same | Only when something is replaced: the behaviour and output that must come out identical, and how that is checked |
| The path in order | Numbered steps. Each: a heading naming the step and where it lands, two or three lines on what it does, then switch, rollback and status (with the PR link once it exists). Timed tasks add a timebox per step and a commit per step. One line under the steps on which ship together and which are independent |
| Side effects and risks | Table: effect, why it matters to a user or operator, how it is handled |
| Done when | Table: acceptance criterion, met by (step), QA on the test environment, status |
| Decisions | Taken: question, decision, why. Open: as choices on the page ([choices.md](choices.md)), the recommended option first and preselected |
| Out of scope | Short list, each with where it goes instead if anywhere |

## Rules

- The outcome comes first; a reader who stops after the header knows what this task does.
- Diagrams before bullets before text. Diagrams are never detail.
- No file names, class names or method signatures; those live in the local plan file and the PR.
- Status on the page follows reality: update it as steps land.
