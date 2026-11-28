# Template: ticket

If the profile's `tracker` has its own ticket template, fill that template and keep these rules.

```markdown
## Context
Two to four short lines: why this exists, what it belongs to, links to the RFC section and the part of the plan it belongs to.

## Goal
One sentence: the outcome when this is done.

## Acceptance criteria
- [ ] Observable behaviour, written so someone can check it without reading code
- [ ] One behaviour per line
- [ ] With the flag off, behaviour is unchanged (when a flag is involved)

## Technical notes (optional)
Only constraints the engineer can't discover alone: a contract to honour, a decision from the RFC, a known trap.
```

## Rules

- Context, Goal and Acceptance criteria are required. Every other section is optional.
- Natural language, short. No walls of text.
- No implementation detail: no file names, functions, libraries, endpoint payloads. How it is built is the engineer's call.
- Each AC is something QA can turn into a check. "Works correctly" is not an AC.
- Priority, estimate and assignee are the team's, set in refinement. Never set them.
