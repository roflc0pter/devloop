# Planning rules

Shared by `plan`, `discover`, `plan-epic`, `plan-execution`, `write-tickets` and `plan-task`.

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

## Read the situation first

Before asking anything, read what kind of work this is from the input, and say it in one line. Ask only what stays unclear and would change the approach.

| Signal in the input | What you can assume | Ask only if unclear |
|---|---|---|
| A coding challenge, take-home or assessment | Not production, not an ongoing product, one person. Quality bar: clean, readable and tested, not production-ready (simple auth, no infrastructure) | Is there a time limit? Live or take-home? Is a UI expected? |
| A ticket from the tracker (a key or link, with a profile set up) | A production app. The profile's environments and process apply: review, QA, rollout, flags | Nothing about quality. The ticket type tells epic from task |
| A ticket of type epic, or several teams involved | The epic path | |
| A prototype, spike or proof of concept | Throwaway code, speed over polish | Which decision should it inform? Is there a time box? |
| A brief with no recognisable context | | Once: what is this for? Give your guess |

Example: "I read this as a coding challenge: not production, so I'll aim for clean and tested, not production-ready. Is there a time limit, live or take-home?"

## Open points: who answers them

Four kinds of open points are never settled by common sense. Each goes to the user as a choice on the page that raises it: a few options with the recommended one first, each with a short title and a sub-line of context explaining the idea, plus a free text field for anything else ([choices.md](../templates/choices.md)). Group them by who answers, so the user can take each group to the right person (see [the agent adapter](../adapters/claude-code.md) for how choices are asked).

| Kind | Who answers | Covers |
|---|---|---|
| **Design decisions** | the engineer | Architecture, stack, structure and conventions, test strategy, conscious simplifications |
| **Product questions** | product or the domain owner | Business rules and domain knowledge, what the product does and doesn't do, numbers and limits, who may do what, behaviour when things go wrong, money, personal data and compliance |
| **Dependency questions** | the team or system that owns it | Interfaces, events, data and contracts that belong to others, and what must stay compatible |
| **Scope and expectations** | whoever brings the work | What it is for, the quality bar, time budget, expected load, what counts as done |

Domain knowledge is not common sense. Whoever knows the domain decides how it works.

Only general software practice that changes neither the design nor the product's behaviour is settled without asking, as a one-line assumption: generated ids, UTC timestamps, invalid input rejected, data gone after a restart for in-memory storage.

A design call too small to put to the user is decided and shown with its reason and the alternative, marked as inferred, so the user can flip it in one sentence.

Never a stage's question too early: "should this field's format be validated?" never comes up before `plan-task`.

## The domain's conventions beat clever readings

Follow the standard behaviour of the domain. When a requirement seems to conflict with it, ask instead of inventing semantics that make the requirement easier to test or build.

## Default order

When the user's input doesn't settle a decision, resolve it in this order:

1. What the user said in this conversation.
2. The profile's `preferences`.
3. The best fit for this context, with the reasoning written down. Judge by the whole job, not by size alone: a small app can still be better served by a framework that covers validation, auth and wiring out of the box.
4. A common default, labelled as one.

When the user overrides a default in review, offer to remember it in `preferences`.

## Quality bar

The quality bar sets the depth of everything. Read it from the situation (see above). Ask only when it stays unclear and would change the approach.

| Bar | Picture | RFC | Execution plan |
|---|---|---|---|
| Exercise or prototype | Full picture; the content gets sharper, not shorter | Thin: key decisions only | Usually none: the task path skips it. If asked for, ordered so that stopping at any point leaves something that works |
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
