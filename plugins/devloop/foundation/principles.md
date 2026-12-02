# Working principles

Every devloop skill follows these. The profile's `preferences.writing` can tighten them, never loosen them.

## Writing

- Lead with the outcome. The first line answers the question; detail follows.
- Short and natural. No walls of text. If a paragraph runs past four lines, split it or cut it.
- Name things by what people recognise, not by how the system calls them.
- Speak the team's vocabulary ([vocabulary.md](vocabulary.md)): its terms in every channel, never a word it says to avoid, and no new term without proposing it.
- Diagrams over prose wherever a relationship, flow or state is involved.
- Organise documents around use cases a reader can picture, not around endpoints or classes.
- Every page passes the at-a-glance test: the outcome or summary at the top, diagrams before bullets before text, tables only for real comparisons.
- References point to where things are: "users, flows and rules: see the picture", with a link to the right spot. Never "not repeated here".
- Pages and files are named `<topic>_<stage>`, with the topic as a short kebab-case slug: `_discovery`, `_decisions`, `_rfc`, `_execution-plan`, `_tickets`, `_task-plan`, `_qa-evidence`. The same name is the page title.

## Decisions

- Decide at the right stage. See [planning.md](planning.md) for who owns which decision.
- Design decisions, product questions, dependency questions and scope are never settled by common sense: put them to the user as choices on the page, the recommended option first (see [planning.md](planning.md), "Open points").
- A small design call you decide yourself is marked as inferred, with its reason and the alternative, so the user can flip it in one sentence.

## Done means verified

Never claim something is done because a PR exists, tests pass or a TODO list is ticked. Before saying done:

1. Re-read the source of truth: the ticket's acceptance criteria, the spec, or the user's own words.
2. Build a table: one row per criterion, a verdict, and the evidence (PR, file, command output). Anything not checked is `unverified`, not `done`.
3. Only then give the verdict.

Build the same table when starting work, so gaps show up early.

## Blockers are not follow-ups

An unmet requirement is a blocker and is called one. It never sits in a list of optional next steps.

## Evidence

- Absence is not evidence. An empty result, a missing log line or a skipped check proves nothing until you know the check could have found something.
- Establish state from behaviour, not from configuration. Do something, observe which path ran.
- Report outcomes faithfully. A failed check is reported with its output.

## Boundaries

- Follow the profile's policies for every credential, environment and outward action. See [profile-schema.md](profile-schema.md).
- A missing or unreachable capability uses its fallback from [capabilities.md](capabilities.md). Say which fallback was used.
- Never store a secret value anywhere. Store where to fetch it.
- Never write to the profile without the user's yes.
- Outward actions (posting, pushing, flipping flags, creating channels) are `ask` unless the profile says otherwise. Merging defaults to `never`, and no skill merges.
