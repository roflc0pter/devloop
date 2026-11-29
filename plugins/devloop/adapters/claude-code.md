# Agent adapter: Claude Code

Skills describe steps in neutral words. This file says how each step is done in Claude Code. Another agent gets its own adapter file with the same table; the skills don't change.

| Neutral step | In Claude Code |
|---|---|
| Ask the user a question | Plain text for an open question |
| Put open points to the user as choices | The AskUserQuestion tool: up to four questions per call, each with two to four options. The option label is the short title, its description the sub-line of context. The recommended option comes first with "(Recommended)" in its label. The tool adds "Other" for free text on its own. More choices than two or three calls hold: publish a `<topic>_decisions` page from [the template](../templates/decisions.md) and ask the user to paste back what its button copies |
| Run an independent review | Spawn the `devloop:reviewer` agent with the Agent tool. Give it the ACs, the diff and the rubric; never your own reasoning |
| Apply review findings | Spawn the `devloop:fixer` agent, or fix in the main session when the findings are few |
| Research in parallel | Spawn read-only research agents on a cheaper model; keep synthesis in the main session |
| Publish a page | The Artifact tool when it is available, otherwise write a single HTML file and give its absolute path (it loads fonts and mermaid from a CDN, so offline the diagrams show as source). Name the file `<topic>_<stage>.html` and give the page the same title |
| Write a living document | The `docs` capability when the profile names one (for example a wiki or docs connector), so the team keeps it up to date. Otherwise a published page that devloop updates in place |
| Read comments on a published page | The artifact comments tool, when the page was published as an artifact |
| Open the PR and watch it | `/ship` when the user types it; otherwise the code-host CLI. Never merge |
| Handle CI and peer comments until merge | `/steward` when the user types it; otherwise watch with the code-host CLI |
| Check back on a schedule | `/loop` in the session, or a scheduled cloud task when the user wants it to run unattended |
| Remember something about the user | The devloop profile, through propose-then-confirm. Claude Code memory is fine for free-form notes, never for credentials or policies |
| Drive a browser | The browser tools in this session; if there are none, mark the check as needing a manual pass |

## Notes

- `/ship` and `/steward` start only when the user types them. Suggest them; never claim to have started them.
- Agents spawned for review start fresh. That is the point: their read must not be anchored on the implementer's.
- When a published page needs diagrams, load mermaid from a pinned CDN version and render explicitly; see [../templates/page-shell.md](../templates/page-shell.md).
- To check that diagrams parse, use a mermaid parser only if one is already available outside the user's repo. Don't install packages for it, and never in the working tree. Otherwise review each diagram's syntax yourself and, where the browser capability exists, open the page and look for a "Diagram failed to render" block, which the page shell shows for every broken diagram.
