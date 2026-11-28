# Capabilities

Skills never name a product. They name a capability, and the profile maps it to whatever the user runs.

| Capability | What a skill uses it for | Examples of what backs it |
|---|---|---|
| `chat` | Read threads, find channels, draft or post messages | Slack, Microsoft Teams, Discord, Mattermost |
| `tracker` | Read and write tickets, epics, checklists | Jira, Linear, GitHub Issues, GitLab Issues, Azure Boards |
| `docs` | Read specs and decision records, publish long-form docs | Confluence, Notion, Google Docs, a docs folder in the repo |
| `code-host` | PRs, reviews, CI status, code search across repos | GitHub, GitLab, Bitbucket, Azure Repos |
| `hosting` | Deploys, logs, release state, process health | Kubernetes, AWS ECS, Fly.io, Google Cloud Run, Vercel, Heroku |
| `flags` | Read and change feature flags and their targeting | LaunchDarkly, Unleash, Flagsmith, ConfigCat, GrowthBook, homegrown |
| `observability` | Metrics, logs, traces, dashboards, alerts | Datadog, Grafana, Sentry, Honeycomb, Elastic |
| `data-access` | Read data to verify behaviour | A read replica, an admin endpoint, a query tool, none |
| `browser` | Drive a real browser for user-facing checks | A browser automation tool or extension |
| `publish` | Put a page (picture, RFC, plan, evidence) where the user can open and share it | An artifact host, a docs tool, a local HTML file |
| `secrets` | Fetch a credential at the moment it is needed | OS keychain, 1Password CLI, Vault, environment variables, a script |

## How a capability is reached

Each mapping in the profile says how to use the tool:

```yaml
capabilities:
  tracker:
    tool: linear
    via: mcp            # mcp | cli | api | file | manual
    ref: linear         # the MCP server name, CLI binary, or API base URL
    notes: "Team key DEV. Epics are projects."
```

## When a capability is missing

A missing or unreachable capability never fails a skill and never counts as "nothing found".

| Missing | Fallback |
|---|---|
| `chat` | Draft the message and hand it to the user to post |
| `tracker` | Write the tickets as Markdown for the user to paste |
| `code-host` | Ask the user for the PR links, the diff or the review comments, and work from what they paste |
| `docs` | Ask the user to paste the document or its relevant part; publish long-form output through `publish` instead |
| `publish` | Write a single HTML file and give its path. It loads fonts and mermaid from a CDN, so offline the diagrams show as source |
| `flags`, `hosting`, `observability` | Prepare the step and the check, and ask the user to run and report it |
| `data-access` | Verify through behaviour, logs or a read route instead, and say so |
| `browser` | Mark user-facing checks as needing a manual pass; never replace them with an API call |
| `secrets` | Name the credential recipe and ask the user to run it and make the value available to the session, for example as an environment variable. Never store the value |

Say which fallback was used in the output.
