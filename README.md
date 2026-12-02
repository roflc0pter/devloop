<p align="center"><img src="plugins/devloop/.claude-plugin/icon.png" alt="devloop icon: a friendly robot head" width="112"></p>

<h1 align="center">devloop</h1>

<p align="center"><b>Discover. Design. Plan. Execute.</b><br>How I deliver software, written down so a coding agent can work the same way.</p>

devloop is a Claude Code plugin.

## Key features

- **From idea to rollout:** one guided workflow for discovery, design, planning, implementation, QA and release.
- **Visual discovery:** personas, use cases, journeys, entities and state diagrams create a shared picture before implementation starts.
- **Decisions you can challenge:** RFCs make assumptions, trade-offs and alternatives explicit and easy to change.
- **Plans built for delivery:** turn a solution into an understandable path to production, with ownership, dependencies and scope.
- **Outcome-focused tickets:** clear context, goals and testable acceptance criteria without prescribing the implementation.
- **Independent self-review:** a separate reviewer and fixer iterate on the code before a human review.
- **Learns from peer review:** turn recurring team feedback into rules for future self-reviews.
- **Speaks your team's language:** adopts the glossary your team already keeps, or starts one from the words in your tickets, docs, chat and code, and keeps it current instead of inventing terms.
- **Evidence-based QA and safe rollout:** verify real user flows, capture evidence and release in reversible steps.
- **Review gates that keep you in control:** devloop asks only consequential questions and pauses before important decisions or external actions.
- **Adapted to your stack and permissions:** a local profile maps devloop to your tools and controls what it may do automatically.

**See it in action:** [a full run](https://roflc0pter.github.io/devloop/examples/gift-subscriptions/) of one feature brief, from the first prompt to a planned ticket, with every prompt and every page devloop produced. More on the [examples site](https://roflc0pter.github.io/devloop/).

## Why

I built devloop to transfer what I know about building software into the AI I work with. I believe effective and efficient collaboration with an LLM comes down to three things: **a good prompt, the right context and relevant data**. The skills and agents provide the prompts. The profile, pictures, decisions, plans and review patterns build context over time. The codebase, tickets, connected tools, tests and runtime evidence provide the data. Together they bring the right experience into the work at the right time, instead of making the agent start from a blank conversation every time.

The process underneath is the four steps at the top. Discovery creates a shared picture of the problem. Design makes the important decisions and their trade-offs visible. Planning turns the solution into a path the team can follow. Execution builds, reviews, tests and rolls it out, while feeding what was learned back into the next cycle.

More than ten years of building software have given me a handful of habits I follow every day:

- **Understand before designing.** Draw who is involved, what they do and how things change state, before anyone talks about endpoints or libraries.
- **Make decisions visible.** Every call I make gets its reason and an alternative, so people can disagree early instead of in review.
- **Ask what matters, with a proposal.** Common sense settles general practice. Design decisions, product rules, dependencies and scope belong to someone: ask them, with a recommended option.
- **Plan the path, not the paperwork.** A plan exists to show the team how the agreed solution becomes real, in whatever shape the work needs.
- **Tickets describe outcomes.** Context, goal and observable acceptance criteria. How to build it belongs to whoever builds it.
- **Review my own work first.** An independent read before I ask a colleague for their time.
- **Test what users see, with evidence.** Then roll out in steps I can take back.

Coding agents make these habits reusable. devloop gives the agent the relevant part of the process for the job in front of it: enough direction to work well, enough context to stay consistent and enough evidence to check the result. It decides what it can with its reasoning on display, asks only what changes the result, and stops wherever a person should look.

It isn't meant to be the one right way. It is the way that works for me, and the profile adapts it to your tools and habits. If parts of it fit how you work, take those.

## The lifecycle

| Phase | Skill | What you get |
|---|---|---|
| Discover | `plan` | A few lines on what kind of work it is and where to start, then the epic or task path |
| | `discover` | The picture: the whole ask restated, personas, use cases, entity and state diagrams, journeys, and the open points as choices with a recommendation |
| Design | `plan-epic` | An RFC with architecture, diagrams and visible decisions |
| Plan | `plan-execution` | The path to live as a living document: a TL;DR, a change map of what changes where, the parts, design rules, ownership, scope |
| | `write-tickets` | Draft tickets with context, goal and observable ACs, for the team to refine |
| | `plan-task` | One ticket as a page: outcome, before and after, the new flow, steps with switch and rollback, side effects, done when |
| Execute | `self-review` | A fresh reviewer agent and a fixer agent, up to five rounds, real code-host reviews |
| | `learn-from-review` | Peer review conventions turned into rules self-review checks next time |
| | `qa` | Browser checks for what users see, automation around it, an evidence page, findings on the ticket |
| | `rollout` | Step by step, with preconditions, signals and rollback. Advisory on production by default |
| | `status-update` | A few casual lines built from real progress |
| Setup | `setup-profile` | Your profile, mostly detected |
| | `vocabulary` | Your team's terms, adopted from an existing glossary or started from the words you already use, then kept current |

Skills stop for your review at the points that matter and never skip them.

## Get started

You need [Claude Code](https://code.claude.com). devloop is plain Markdown skills, so there is nothing else to install.

**1. Install**

```bash
claude plugin marketplace add roflc0pter/devloop
claude plugin install devloop@devloop
```

Or from inside a session: `/plugin marketplace add roflc0pter/devloop`, then `/plugin install devloop@devloop`.

**2. Tell it about your setup** (about five minutes)

```
/devloop:setup-profile
```

It looks at your connected tools, the CLIs on your PATH and the repo you're in, shows you a draft, and asks only what it can't detect: what it may do on production, and whether it may post to chat and trackers on its own or only draft. Nothing is written until you say yes. You can skip this and come back later; every skill falls back to asking.

**3. Hand it your first piece of work**

```
/devloop:plan Members of our book club app should be able to lend books to each other, with a due date and reminders.
```

`plan` reads it and answers in a few lines, for example: "**Task.** One feature one person can build. I'd draw a compact picture first, then a task plan. Go?" Say go and you get **the picture**: who is involved, what they do, the entities and their states, the main journeys, and the few questions common sense can't settle. You review it, then devloop moves on to the next step, stopping for your review each time. An epic gets a full picture, an RFC, the path to live and tickets; a single ticket goes straight to a one-screen task plan.

Every skill can also be called on its own, for example `/devloop:plan-task <ticket>` or `/devloop:self-review <PR>`.

**Update or remove**

```bash
claude plugin marketplace update devloop && claude plugin update devloop@devloop   # then restart Claude Code
claude plugin uninstall devloop@devloop
```

Auto-update is off by default for marketplaces outside Anthropic's own. To get new versions automatically, open `/plugin`, go to Marketplaces, select devloop and turn on auto-update.

Your profile is a separate file, so updates never touch it. When a release changes the profile shape, `setup-profile` offers to upgrade it.

## Your profile

devloop never names a product in its skills. It names a capability (chat, tracker, docs, code host, hosting, flags, observability, data access, browser, publish, secrets) and your profile maps it to what you use: Slack or Teams, Jira or Linear, GitHub or GitLab, Heroku or Kubernetes.

It also points to your team's vocabulary: a glossary page you already keep, or an internal one at `.devloop/vocabulary.md` that devloop starts with you. Every skill writes in those terms, and proposes new or changed ones instead of inventing words.

The profile lives at `~/.config/devloop/profile.yml`, never leaves your machine, and never holds a secret value. It records where a secret lives and how to fetch it, and a policy for every credential, environment and outward action: `auto`, `ask` or `never`. When a skill hits something it doesn't know, it asks once, does the step with you, and proposes an entry. Nothing is written without your yes.

Working in a repo whose tools differ from your usual ones, say a side project on GitHub Issues when work uses Jira? Put a `.devloop.local.yml` in that repo (and in its `.gitignore`); its entries replace the matching ones in your profile.

See [the profile reference](plugins/devloop/foundation/profile-schema.md) and [a full example](plugins/devloop/examples/profile.example.yml). To check a profile by hand, from a clone of this repo: `pip install pyyaml jsonschema`, then `python3 scripts/validate-profiles.py ~/.config/devloop/profile.yml`. Without a clone, `/devloop:setup-profile update` reviews it with you.

## Other agents

The skills are written in neutral steps ("run an independent review", "publish the page"). [An adapter file](plugins/devloop/adapters/claude-code.md) says how each step is done in Claude Code. Adapters for other agents can be added without touching the skills.

## Evals

Every promise in this README has an eval case that checks it: few questions, outcome-only tickets, no secrets in the profile, nothing written without your yes, stopping for your review, draft-only chat, advisory production rollout (also when the profile doesn't set it), the per-project override, the profile's tools instead of assumed ones, the team's vocabulary instead of made-up words.

```bash
claude plugin eval plugins/devloop --allow-tools Write Edit Bash --judge-model sonnet
```

Cases live in `plugins/devloop/evals/`, generated from `scripts/gen-evals.py`. Fictional stacks in `fixtures/profiles/`, validated by CI and read by the generator, check that the skills follow the profile instead of assuming tools. Each case also runs once without the plugin, so the report shows what devloop changes. In that mode the `fires-*` and `not-*` graders show whether a skill triggered but don't count towards the score; the behaviour graders carry it.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Apache 2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE). Contributions are welcome under the [contributor agreement](CLA.md).
