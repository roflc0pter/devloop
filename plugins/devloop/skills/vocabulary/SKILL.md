---
name: vocabulary
description: Finds, starts and maintains the team's vocabulary, the shared terms every devloop skill speaks. Adopts an existing glossary or ubiquitous-language page when the team has one and records it in the profile; otherwise starts an internal vocabulary from the words the team already uses in its tickets, docs, chat and code. Proposes new and changed terms, and checks a text or a pull request against the vocabulary. Use when the user mentions a glossary, vocabulary, ubiquitous language or domain terms, shares a link to one, corrects a word ("we don't call it that"), or asks to check wording.
argument-hint: "[<link to an existing vocabulary> | update | check <text or link>]"
---

# Vocabulary

Goal: devloop uses the words the team uses, in every channel, and the vocabulary stays current without anyone having to maintain it by hand.

Read first: [vocabulary.md](../../foundation/vocabulary.md), [principles.md](../../foundation/principles.md), the template [vocabulary.md](../../templates/vocabulary.md), and the profile's `vocabulary` and `actions.update-vocabulary`.

## 1. Find what exists

- The profile's `vocabulary.sources` and `vocabulary.local`, and any link the user gave.
- In the repo: `.devloop/vocabulary.md`, glossary or ubiquitous-language files (`GLOSSARY.md`, `docs/glossary*`, `CONTEXT.md`), and decision records that define terms.
- Through `docs`: pages titled or labelled glossary, vocabulary, terminology or ubiquitous language in the team's spaces. Through `chat`: pinned glossaries in the team's channels.

Show what you found in a few lines, with links, and ask which of them the team uses, the most specific and most recent one recommended. A missing `docs` or `chat` capability means those places weren't searched: say so, and ask the user for a link instead.

## 2. Adopt an existing one

For each source the user confirms:

- Read it. Note its scope (which teams or areas it covers), its shape (columns such as term, meaning, in code, avoid) and its change process, when it states one.
- Propose the profile entry, showing the exact YAML, and write it after a yes:

```yaml
vocabulary:
  sources:
    - name: "Lending vocabulary"
      ref: "https://wiki.example/lending/vocabulary"
      scope: "Lending and membership teams"
      changes: "Comment on the page, note in #lending, edit after a week without objection"
```

Never copy a shared source into the internal file. Copies drift; skills read the source live.

## 3. Start an internal one

When the team has none, or none covers the area at hand:

1. **Harvest.** Collect the words in use for the area: the brief, recent tickets, docs, chat threads, and the code (domain models, enums, states, events). For each concept, note every word used for it and where.
2. **Sort.** A concept with one word becomes a term. Two words for one concept, or one word for two concepts, becomes an open point put to the user as a choice ([choices.md](../../templates/choices.md)), the word most used recommended first. A rule the team already follows, like the domain's standard term, needs no question.
3. **Draft** the file from the template: terms by area, their meaning as the team uses them, the names in code, the words to avoid, and the change log's first line.
4. **Write** to `vocabulary.local` (default `.devloop/vocabulary.md`) after a yes, and offer to record the path in the profile. Suggest committing it so the whole team shares it.

Keep it to the terms the work needs now. It grows as the work goes on.

## 4. Update

With `update`, or when the user corrects a word:

- Collect signals since the last change log entry, from the places in step 1 (vocabulary.md, "Keeping it up to date").
- Show the proposals together, each as the exact entry and where it goes.
- Write, comment or draft as vocabulary.md says for the internal file and for shared sources.

## 5. Check

With `check <text or link>` (a page, a ticket, a pull request, a draft message):

- List each word the vocabulary says to avoid, with the term to use instead, and each concept named without a term, with the word the team uses most.
- Propose the corrected wording. Change only the user's own drafts, after a yes. Someone else's text gets a suggestion, never an edit.

## Rules

- Every entry comes from words the team uses or a choice the user made. Never fill the vocabulary with terms you made up.
- Never paraphrase a source's meaning into something stronger than it says.
- A proposal that contradicts a shared source is shown as a conflict for the user to settle, never written silently.
