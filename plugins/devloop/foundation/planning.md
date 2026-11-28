# Planning rules

Shared by `start`, `discover`, `plan-epic`, `plan-execution`, `write-tickets` and `plan-task`.

## Phases

| Phase | Skills | Question it answers |
|---|---|---|
| Discovery | `discover` | What are we dealing with? |
| Solution design | `plan-epic` | What do we build, and in what shape? |
| Execution | `plan-execution`, `write-tickets`, `plan-task` and the delivery skills | In what order, by whom, and how? |

## Who decides what

Each stage owns its decisions and hands the rest down. Never make a lower stage's decision early.

| Stage | Decides | Hands down |
|---|---|---|
| `discover` | Who the users are, what they do, the domain model, the rules in the brief | Everything about the solution |
| `plan-epic` | Architecture style, framework, module boundaries, state model, scope in and out, quality bar, compatibility strategy, which flags exist | Order, ticket cut, endpoint shapes, libraries, validation rules |
| `plan-execution` | The path to live in the shape the work needs (steps, stages, lanes or milestones), what unblocks parallel work, rollout sequence, communication, ticket titles | Ticket content, how each piece is built |
| `write-tickets` | Ticket content: context, goal, observable ACs | How it is built |
| `plan-task` | Endpoint shape, libraries, validation, wiring, tests, where the flag check sits | Nothing; this is the bottom |

Example: "should this field's format be validated?" never comes up before `plan-task`.

## The triage test

Before asking anything, apply one test: **does a different answer change the shape of the result?** Shape means architecture, scope, sequencing, or a diagram in the picture.

- **Yes, and it can't be inferred:** ask now, in one batch, before producing anything. These are blocking questions.
- **Yes, but it can be inferred:** decide it, and show the decision with its reason and the alternative.
- **No:** not this stage's call. Don't ask, don't decide, hand it down.
- **Common sense settles it:** state it as an assumption. Never ask it.

Expect zero to three questions per epic. Thirty questions means the test was skipped.

## Default order

When the user's input doesn't settle a decision, resolve it in this order:

1. What the user said in this conversation.
2. The profile's `preferences`.
3. The best fit for this context, with the reasoning written down. Judge by the whole job, not by size alone: a small app can still be better served by a framework that covers validation, auth and wiring out of the box.
4. A common default, labelled as one.

When the user overrides a default in review, offer to remember it in `preferences`.

## Quality bar

The quality bar sets the depth of everything. Read it from the input ("one-hour live exercise", "production, several teams"). If it isn't given and can't be inferred, it is a blocking question.

| Bar | Picture | RFC | Execution plan |
|---|---|---|---|
| Exercise or prototype | One screen | Thin: key decisions only | Ordered so that stopping at any point leaves something that works |
| Single team, production | Full | Full | Contracts first, lanes, rollout |
| Several teams | Full | Full, per-team impact | Plus sign-off gates, channels, status rhythm |

## Before planning: the transition scan

Run [transition-scan.md](transition-scan.md) at the start of `discover`, `plan-epic` and `plan-task`. It takes a minute or two.

## Rollout runs through every stage

| Stage | Rollout responsibility |
|---|---|
| `plan-epic` | Compatibility strategy (additive contracts, versioning, forced update), which flags exist |
| `plan-execution` | Flag sequence against each repo's release cycle, preconditions per step, a cleanup step when flags or old paths remain |
| `write-tickets` | ACs for the flag-off state, cleanup tickets |
| `plan-task` | Where the flag check sits, how the old path keeps working |
| `self-review` | Older clients and deploy overlap still work, flag-off path intact |
| `qa` | Flag on and flag off, older client versions where the profile says it matters |
| `rollout` | Executes the plan |

Two defaults: ship the server before the clients (dark first, then clients that can read it, then flags on), and assume old app versions stay alive until the profile's support floor moves past the change.
