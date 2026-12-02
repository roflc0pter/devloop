# Agent adapter: Claude Code

Skills describe steps in neutral words. This file says how each step is done in Claude Code. Another agent gets its own adapter file with the same table; the skills don't change.

| Neutral step | In Claude Code |
|---|---|
| Ask the user a question | Plain text for an open question |
| Put open points to the user as choices | On the published page, as choices ([the template](../templates/choices.md)). Never ask in the same turn the page is published; see "Choices and answers" below |
| Run an independent review | Spawn the `devloop:reviewer` agent with the Agent tool. Give it the ACs, the diff and the rubric; never your own reasoning |
| Apply review findings | Spawn the `devloop:fixer` agent, or fix in the main session when the findings are few |
| Research in parallel | Spawn read-only research agents on a cheaper model; keep synthesis in the main session |
| Publish a page | The Artifact tool when it is available, otherwise write a single HTML file and give its absolute path (it loads fonts and mermaid from a CDN, so offline the diagrams show as source). Name the file `<topic>_<stage>.html` and give the page the same title |
| Write a living document | The `docs` capability when the profile names one (for example a wiki or docs connector), so the team keeps it up to date. Otherwise a published page that devloop updates in place |
| Read comments on a published page | The artifact comments tool, when the page was published as an artifact |
| Open the PR and watch it | `/ship` when the user types it; otherwise the code-host CLI. Never merge |
| Handle CI and peer comments until merge | `/steward` when the user types it; otherwise watch with the code-host CLI |
| Check back on a schedule | `/loop` in the session, or a scheduled cloud task when the user wants it to run unattended |
| Remember a team term | The vocabulary: the shared source or the internal file ([vocabulary.md](../foundation/vocabulary.md)). Never Claude Code memory, which the team can't see |
| Remember something about the user | The devloop profile, through propose-then-confirm. Claude Code memory is fine for free-form notes, never for credentials or policies |
| Drive a browser | The browser tools in this session; if there are none, mark the check as needing a manual pass |

## Notes

- `/ship` and `/steward` start only when the user types them. Suggest them; never claim to have started them.
- Agents spawned for review start fresh. That is the point: their read must not be anchored on the implementer's.
- When a published page needs diagrams, load mermaid from a pinned CDN version and render explicitly; see [../templates/page-shell.md](../templates/page-shell.md).
- To check that diagrams parse, use a mermaid parser only if one is already available outside the user's repo. Don't install packages for it, and never in the working tree. Otherwise review each diagram's syntax yourself and, where the browser capability exists, open the page and look for a "Diagram failed to render" block, which the page shell shows for every broken diagram.

## Choices and answers

- Publish with the Artifact tool and `capabilities: {db: {}}`, so every pick is saved as the user makes it. Open the page.
- In the chat, say how many choices wait on the page and who answers them, and ask the user to read it first. Never list or restate the questions in the chat: they are read on the page. Offer two ways back: answer on the page and say so, or say "ask me". Then stop.
- Answered on the page: read the `answers` collection with the ArtifactData tool (`list`), one document per choice; its `answer` field is the answer (free text wins over the preselected option). Count a document only when its `question` matches a choice still open on the page and its option still exists there (or it has free text); any other choice is unanswered. Read the page's comments with the artifact comments tool.
- "Ask me": the AskUserQuestion tool, up to four questions per call, the option label as the short title, its description as the sub-line, the recommended option first with "(Recommended)" in its label.
- A plain HTML file saves nothing. Offer "Copy my answers" and paste, or "ask me", never "answer on the page and say so".
