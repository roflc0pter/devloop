# Vocabulary

devloop speaks the team's language. Every page, ticket, review, chat draft and new name in code uses the words the team already uses, and never invents a new word for something that already has one.

## Where it lives

| Source | What it is | Set in |
|---|---|---|
| Shared vocabularies | Glossaries the team or the wider organisation already keeps, for example a wiki page that a whole department agreed on | `vocabulary.sources` in the profile |
| The internal vocabulary | A file devloop keeps for terms no shared vocabulary covers, or for a team that has none | `vocabulary.local`, default `.devloop/vocabulary.md` in the repo |

A shared vocabulary wins over the internal one. When a shared source defines a term the internal file also has, propose replacing the internal entry with a pointer to the source.

Every skill that writes for people reads them at its start: a page through the `docs` capability, live, never from memory. A source that can't be read is named as unread, and its terms are not guessed.

No source and no internal file: say so once, offer the `vocabulary` skill to start one, and continue with the words the brief, the tickets and the code use.

## Using it

- Use the term for the concept everywhere: pages, tickets, pull request descriptions and reviews, chat drafts, commit messages.
- Never use a word the vocabulary lists to avoid, also when the input uses it. Quote the input as written, then continue with the term.
- New code, events, API resources and tables are named with the terms. Existing names are not renamed for the sake of it.
- When a name in code differs from the term, say so once: "the loan (`rental` in the code)".
- Write abbreviations as the vocabulary does. One it doesn't expand is written out the first time.
- A source can set its own rules of use. Follow them.

## Not inventing terms

A concept without an entry usually has a name already. Look, in this order: the user's own words and the brief, the tracker, the docs, chat in the area, the code. Use the word the team uses most, and say where it came from when that isn't obvious.

Only when nobody names it yet, propose a term as a choice (planning.md, "Open points"), the recommended option first, and mark it `proposed` until it is answered. Never coin a term silently, and never vary a term for style.

## Keeping it up to date

Propose-then-confirm, like the profile. These signals lead to a proposal:

| Signal | Proposal |
|---|---|
| The user or a reviewer corrects a word | The term, with the corrected word under avoid |
| Two words for one thing, or one word for two things, in tickets, docs or chat | A term and its avoid entries, as a choice when it isn't clear which word wins |
| A word the team keeps using that has no entry | A new entry, with the meaning as the team uses it |
| An answered open point that named something | The agreed term |
| A term the team changed or retired | The change, with what replaces it |

Collect the proposals while a skill works and show them together at its end, each as the exact entry and where it would go. Never interrupt the work for a single term. Then:

- **New term in a shared source's scope:** the source gets it, not the internal file.
- **Internal vocabulary:** write after a yes, and add a line to its change log.
- **Shared vocabulary:** follow the source's own change process when it states one (for example a comment first, a note in a channel, the edit after agreement), under `actions.update-vocabulary`, `ask` when unset. With `draft-only`, `never` or no way to write, hand the drafted change to the user. Never edit a shared source silently, and never settle a disputed term by editing it.
