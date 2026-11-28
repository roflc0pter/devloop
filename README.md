# devloop

How I deliver software, from the first look at a problem to a staged rollout, written down so a coding agent can work the same way.

devloop is a Claude Code plugin. You give it context, data and a good prompt; it gives you a visual picture of the problem, an RFC where every inferred decision is visible and easy to flip, a plan for the path to live that you can walk your team through, outcome-only tickets, task plans, an independent self-review, evidence-based QA, a staged rollout and casual status updates. It learns your tools, your access limits and your preferences through a personal profile, so it works on any stack.

## Why

I have been building software for more than ten years. Over that time my way of working settled into a shape, and most of it was learned the hard way: projects that ran long because nobody drew the picture first, migrations that stalled halfway, decisions that surfaced only in review, releases that had to be rolled back. After each of those I looked back at what actually worked and kept it.

What came out of that is a handful of habits I follow every day:

- **Understand before designing.** Draw who is involved, what they do and how things change state, before anyone talks about endpoints or libraries.
- **Make decisions visible.** Every call I make gets its reason and an alternative, so people can disagree early instead of in review.
- **Ask only what matters.** Common sense settles most questions. The few it can't settle are the ones worth someone's time.
- **Plan the path, not the paperwork.** A plan exists to show the team how the agreed solution becomes real, in whatever shape the work needs.
- **Tickets describe outcomes.** Context, goal and observable acceptance criteria. How to build it belongs to whoever builds it.
- **Review my own work first.** An independent read before I ask a colleague for their time.
- **Test what users see, with evidence.** Then roll out in steps I can take back.

Coding agents didn't make these habits obsolete. They made them more valuable, because an agent repeats whatever process it is given, good or bad. There are many ways to work with one: from no process at all, a plain "finish ticket X", to writing a full specification up front and having it filled in. devloop is my everyday process, handed to the agent: it gets the context and the data, decides what it can with its reasoning on display, asks only what changes the result, and stops wherever a person should look.

It isn't meant to be the one right way. It is the way that works for me, and the profile adapts it to your tools and habits. If parts of it fit how you work, take those.

## The lifecycle

| Phase | Skill | What you get |
|---|---|---|
| Entry | `plan` | A few lines on what kind of work it is and where to start, then the epic or task path |
| Discovery | `discover` | The picture: personas, use cases, entity and state diagrams, journeys, and only the questions common sense can't settle |
| Solution design | `plan-epic` | An RFC with architecture, diagrams and visible decisions |
| Execution | `plan-execution` | The path to live you can pitch: steps, stages, lanes or milestones as the work needs, rollout, communication, ticket titles |
| | `write-tickets` | Draft tickets with context, goal and observable ACs, for the team to refine |
| | `plan-task` | One ticket, one screen: approach, steps, tests, flag notes |
| | `self-review` | A fresh reviewer agent and a fixer agent, up to five rounds, real code-host reviews |
| | `learn-from-review` | Peer review conventions turned into rules self-review checks next time |
| | `qa` | Browser checks for what users see, automation around it, an evidence page, findings on the ticket |
| | `rollout` | Step by step, with preconditions, signals and rollback. Advisory on production by default |
| | `status-update` | A few casual lines built from real progress |
| Setup | `setup-profile` | Your profile, mostly detected |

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

Your profile is a separate file, so updates never touch it. When a release changes the profile shape, `setup-profile` offers to upgrade it.

## Your profile

devloop never names a product in its skills. It names a capability (chat, tracker, docs, code host, hosting, flags, observability, data access, browser, publish, secrets) and your profile maps it to what you use: Slack or Teams, Jira or Linear, GitHub or GitLab, Heroku or Kubernetes.

The profile lives at `~/.config/devloop/profile.yml`, never leaves your machine, and never holds a secret value. It records where a secret lives and how to fetch it, and a policy for every credential, environment and outward action: `auto`, `ask` or `never`. When a skill hits something it doesn't know, it asks once, does the step with you, and proposes an entry. Nothing is written without your yes.

Working in a repo whose tools differ from your usual ones, say a side project on GitHub Issues when work uses Jira? Put a `.devloop.local.yml` in that repo (and in its `.gitignore`); its entries replace the matching ones in your profile.

See [the profile reference](plugins/devloop/foundation/profile-schema.md) and [a full example](plugins/devloop/examples/profile.example.yml). To check a profile by hand, from a clone of this repo: `pip install pyyaml jsonschema`, then `python3 scripts/validate-profiles.py ~/.config/devloop/profile.yml`. Without a clone, `/devloop:setup-profile update` reviews it with you.

## Other agents

The skills are written in neutral steps ("run an independent review", "publish the page"). [An adapter file](plugins/devloop/adapters/claude-code.md) says how each step is done in Claude Code. Adapters for other agents can be added without touching the skills.

## Evals

Every promise in this README has an eval case that checks it: few questions, outcome-only tickets, no secrets in the profile, nothing written without your yes, stopping for your review, draft-only chat, advisory production rollout (also when the profile doesn't set it), the per-project override, the profile's tools instead of assumed ones.

```bash
claude plugin eval plugins/devloop --allow-tools Write Edit Bash --judge-model sonnet
```

Cases live in `plugins/devloop/evals/`, generated from `scripts/gen-evals.py`. Fictional stacks in `fixtures/profiles/`, validated by CI and read by the generator, check that the skills follow the profile instead of assuming tools. Each case also runs once without the plugin, so the report shows what devloop changes. In that mode the `fires-*` and `not-*` graders show whether a skill triggered but don't count towards the score; the behaviour graders carry it.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Apache 2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE). Contributions are welcome under the [contributor agreement](CLA.md).
