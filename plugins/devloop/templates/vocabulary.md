# Template: internal vocabulary

The file `vocabulary` writes when a team has no vocabulary of its own yet, at `vocabulary.local` (default `.devloop/vocabulary.md`). It belongs to the repo, so the team can read and edit it. The rules for using it are in [vocabulary.md](../foundation/vocabulary.md).

```markdown
# <Team or area> vocabulary

The words <team> uses for <area>. devloop speaks them in every page, ticket, review and chat draft, and proposes changes here instead of inventing words. Anyone on the team can edit this file.

Shared vocabularies that win over this file: <links from vocabulary.sources, or "none">.

## How to change it

Propose a term, a change or a retirement in a pull request, or say "we call it …" to devloop. A disputed term is settled in discussion, then edited here.

## <Area, for example: Loans and members>

| Term | Meaning | In code today | Avoid |
|---|---|---|---|
| **<Term>** | <What it means, in one or two sentences the team would agree with> | `<ClassName>`, `<table_name>` | "<word>", "<word>" |

## Words we retire

| Word | Why | Say instead |
|---|---|---|
| "<word>" | <Why it causes confusion> | "<term>" |

## Open points

- **<Concept>.** <The words in use and where>. Proposed: "<term>".

## Change log

| Date | Change | Source |
|---|---|---|
| <YYYY-MM-DD> | Started from the words in <tickets, docs, chat, code> | devloop `vocabulary` |
```

## Rules

- One concept, one term. The avoid column lists every other word in use for it.
- "In code today" is a map for readers, not a rename list. Leave it empty when there is no code yet.
- Meanings describe the concept as the team uses it, in plain words, not the implementation.
- Group terms by area once there are more than about fifteen.
- Every entry came from somewhere the team uses it or from a choice the user made. A term nobody uses yet sits under open points until it is chosen.
