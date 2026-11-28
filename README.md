# devloop

The delivery lifecycle for coding agents, from discovery to rollout, without the questionnaire.

devloop is a Claude Code plugin. You give it context, data and a good prompt; it gives you a visual picture of the problem, an RFC where every inferred decision is visible and easy to flip, a contracts-first execution plan, outcome-only tickets, task plans, an independent self-review, evidence-based QA, a staged rollout and casual status updates. It learns your tools, your access limits and your preferences through a personal profile, so it works on any stack.

## Why

Most spec-driven tools ask dozens of questions at the wrong stage: which validator, which endpoint shape, which field format, before anyone understands the problem. devloop asks only what changes the shape of the result and can't be inferred. Everything else becomes a decision with its reason, shown where you review it.

## The lifecycle

| Phase | Skill | What you get |
|---|---|---|
| Entry | `start` | Discovery at the right size, then the epic or task path |
| Discovery | `discover` | The picture: personas, use cases, entity and state diagrams, journeys, and only the questions common sense can't settle |
| Solution design | `plan-epic` | An RFC with architecture, diagrams and visible decisions |
| Execution | `plan-execution` | Milestones, parallel lanes, rollout, communication, ticket titles |
| | `write-tickets` | Draft tickets with context, goal and observable ACs, for the team to refine |
| | `plan-task` | One ticket, one screen: approach, steps, tests, flag notes |
| | `self-review` | A fresh reviewer agent and a fixer agent, up to five rounds, real code-host reviews |
| | `learn-from-review` | Peer review conventions turned into rules self-review checks next time |
| | `qa` | Browser checks for what users see, automation around it, an evidence page, findings on the ticket |
| | `rollout` | Step by step, with preconditions, signals and rollback. Advisory on production by default |
| | `status-update` | A few casual lines built from real progress |
| Setup | `setup-profile` | Your profile, mostly detected |

Skills stop for your review at the points that matter and never skip them.

## Install

```bash
claude plugin marketplace add roflc0pter/devloop
claude plugin install devloop@devloop
```

Then, in a session:

```
/devloop:setup-profile
/devloop:start <paste a brief, a ticket or a challenge>
```

## Your profile

devloop never names a product in its skills. It names a capability (chat, tracker, docs, code host, hosting, flags, observability, data access, browser, publish, secrets) and your profile maps it to what you use: Slack or Teams, Jira or Linear, GitHub or GitLab, Heroku or Kubernetes.

The profile lives at `~/.config/devloop/profile.yml`, never leaves your machine, and never holds a secret value. It records where a secret lives and how to fetch it, and a policy for every credential, environment and outward action: `auto`, `ask` or `never`. When a skill hits something it doesn't know, it asks once, does the step with you, and proposes an entry. Nothing is written without your yes.

See [the profile reference](plugins/devloop/foundation/profile-schema.md) and [a full example](plugins/devloop/examples/profile.example.yml).

## Other agents

The skills are written in neutral steps ("run an independent review", "publish the page"). [An adapter file](plugins/devloop/adapters/claude-code.md) says how each step is done in Claude Code. Adapters for other agents can be added without touching the skills.

## Evals

```bash
claude plugin eval plugins/devloop
```

Cases live in `plugins/devloop/evals/`, generated from `scripts/gen-evals.py`. Two fictional stacks in `fixtures/profiles/` check that the skills follow the profile instead of assuming tools.

## Licence

Apache 2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE). Contributions are welcome under the [contributor agreement](CLA.md).
