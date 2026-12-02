---
name: self-review
description: Reviews the user's own pull request before peers see it, using two independent agents, a reviewer that starts fresh and whose findings are posted as a real code-host review, and a fixer that addresses, replies and resolves, for up to five rounds. Always checks that the change does what the ticket asks and that other code paths touching the changed code still behave, plus the user's own rubric. Use when a PR is open and the user wants it reviewed before asking colleagues, says "review my PR", "self-review" or "get this ready for review".
argument-hint: "<PR link or number>"
---

# Self-review

Goal: peers only see a PR that already does what the ticket asks, breaks nothing nearby, and follows the team's conventions.

Read first: [principles.md](../../foundation/principles.md), the profile's `review`, `actions.post-pr-review` and `actions.push-to-pr`, and [the agent adapter](../../adapters/claude-code.md) for how agents are spawned.

## 1. Gather

- The PR diff and description, through the `code-host` capability.
- No code-host access: use a diff the user pasted, or ask for one. Say that the review can't be posted on the PR and show the findings in chat instead.
- The ticket's ACs. No ticket: the PR description's stated intent, and say that is what was used.
- The rubric: every file in `review.rubric` that exists, plus `review.learned` (default `.devloop/review-patterns.md` in the repo), plus the team's vocabulary ([vocabulary.md](../../foundation/vocabulary.md)).

## 2. The loop

Up to `review.max_rounds` (default 5) rounds:

1. **Reviewer** (the `reviewer` agent). Give it the ACs, the diff and the rubric. Never give it the implementer's reasoning or your own opinion; its read must not be anchored. It returns findings, each marked `important` or `nit`, with file and line.
2. **Post** the findings as a real review on the PR, following `actions.post-pr-review`. When that is `ask`, show them first.
3. **Fixer** (the `fixer` agent, or the main session when findings are few). Give it both policies. It addresses each finding: fix it, or reply with why it stays. Pushing follows `actions.push-to-pr`, replying and resolving follow `actions.post-pr-review`, both `ask` when unset: show them and act after a yes.
4. **Next round** only when the reviewer reported at least one `important` finding. Nits are fixed or answered, but they never start another round.

Stop when a round has no important findings, or the cap is reached.

## 3. What the reviewer always checks

- **Does it do what was asked?** Map each AC to the code that implements it. An AC with no code is an important finding.
- **Side effects:** for every function, query, contract or shared module the diff touches, find the other callers and readers. Did their behaviour change?
- **Compatibility:** older clients, the previous release running during a deploy overlap, the flag-off path.
- **The rubric:** conventions, principles, decision records, learned patterns.
- **Vocabulary:** new names in code and the PR's own text use the team's terms, never a word the vocabulary says to avoid. Existing names are not flagged.
- **Tests:** the ACs and the side-effect paths are covered.

## 4. Report

Short:

- Rounds run, findings fixed, findings answered with a reason.
- **Anything still open after the loop is a blocker** and is listed as one, with why it wasn't fixed.
- Then suggest asking peers for review (see [the agent adapter](../../adapters/claude-code.md); `/steward` can watch the PR from there).

## Rules

- Never merge. Never approve your own PR on the code host.
- Don't rewrite the PR's approach in review. The design was decided earlier; review checks it was built right.
