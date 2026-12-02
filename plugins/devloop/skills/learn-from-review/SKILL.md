---
name: learn-from-review
description: Reads peer review comments on the user's pull requests and turns the ones that express a lasting convention into proposed entries for the self-review rubric, so the same comment never has to be made twice. Use after a PR is reviewed or merged, when the user says "learn from this review", "remember what the reviewer said", or periodically over recent merged PRs.
argument-hint: "<PR link, or 'recent'>"
---

# Learn from review

Goal: a reviewer's convention comment becomes a rule self-review checks next time.

Read first: [principles.md](../../foundation/principles.md), the profile's `review.learned` (default `.devloop/review-patterns.md` in the repo).

## 1. Collect

- One PR, or `recent`: the user's PRs merged in the last two weeks, through the `code-host` capability.
- No `code-host`: ask the user to paste the comments (for `recent`, from the PRs they want covered), and say that fallback was used.
- Only human comments. Skip bots, CI and the user's own replies.

## 2. Sort each comment

| Kind | Example | What to do |
|---|---|---|
| Convention | "We name booleans as questions", "Errors from this layer are always wrapped" | Propose a pattern |
| Naming: a word the team uses, or one it doesn't | "We call these loans, not rentals" | Propose a vocabulary entry ([vocabulary.md](../../foundation/vocabulary.md)), not a review pattern |
| Design feedback for this change only | "Could this be a separate use case?" | Skip |
| Bug in this change | "This misses the empty case" | Skip; it was fixed in the PR |
| Question | "Why this timeout?" | Skip, unless the answer is a convention |

A convention is stated once by a reviewer and would apply to other PRs. Check `review.learned` and the rubric files first; if it is already there, note a repeat instead of adding a duplicate.

## 3. Propose

Show each proposed pattern:

```markdown
### <short rule>
- Check: <what the reviewer looks for, one line>
- Source: <PR link>, <date>
```

Patterns describe the code, never the person who commented.

## 4. Write

After the user's yes, append to `review.learned`. The file belongs to the repo, so the team can see and edit it. Suggest committing it with the next change.

## Rules

- Never paraphrase a comment into something stronger than the reviewer said.
- A pattern that contradicts a rubric file is shown as a conflict for the user to settle, never written silently.
