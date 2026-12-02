# Changelog

## 1.2.0 (2026-12-02)

devloop speaks the team's language instead of making up its own.

- New `vocabulary` skill. It adopts a glossary the team already keeps (a wiki page, a repo file) and records it in the profile, or starts an internal vocabulary at `.devloop/vocabulary.md` from the words already used in tickets, docs, chat and code, with clashes put to the user as choices. It proposes new and changed terms, and checks a text or a pull request against the vocabulary.
- New foundation rules in `vocabulary.md`, linked from the working principles: every skill uses the team's terms in every channel, never a word the vocabulary says to avoid, and never coins a term without proposing it. Proposals are collected and shown at the end of a skill, written after a yes, and a shared vocabulary is changed only through its own change process.
- Profile: a `vocabulary` section (shared sources with scope and change process, and the internal file's path) and an `update-vocabulary` action, `ask` when unset.
- `setup-profile` looks for an existing vocabulary, `discover` and `plan-epic` name new things with it, `write-tickets` and `status-update` write in it, `self-review` checks new names against it, and `learn-from-review` turns naming comments into vocabulary entries.
- Template for the internal vocabulary. Three new eval cases.

## 1.1.2 (2026-11-30)

- Open points are answered on the page itself. The picture, the RFC, the task plan and the decisions page show each one as a choice: options with the recommended one preselected, a line of context each, and a free text field. The page shell styles them and saves every pick as it is made when the page is a Claude artifact, so the user comes back and says "answered" and devloop reads the answers. A plain HTML file gets a "Copy my answers" button instead. Nothing is asked before the user has read the page, and the chat says how many choices wait without repeating them; then they answer on it, or ask for the questions in the chat. Before, pages showed them as plain text and the choices only came up as prompts in the terminal.
- The decisions template is now `choices.md`, the building block every page uses. The chat questions come only on request, after the page was read.
- The discover eval fails a page that shows open points as plain text, and a new case checks that discover lets the page be read before asking anything.

## 1.1.1 (2026-11-29)

- `status-update` reads closed and superseded pull requests with their comments, and QA findings wherever they were recorded, before calling anything unverified (#35). New eval case for a finding that only exists on a closed pull request.

## 1.1.0 (2026-11-29)

The first feedback round, from comparing devloop's pages with the owner's own work on real tasks.

- `plan` reads the situation from the input (a coding challenge, a tracker ticket, an epic, a spike), says it in one line, and asks only what stays unclear and changes the approach.
- Open points are sorted by who answers them: design decisions, product questions, dependency questions, scope and expectations. None of them is settled by common sense; each goes to the user as a choice with the recommended option first, each option with a title and a line of context, plus free text. In Claude Code this uses the question tool, with a new decisions page for longer lists.
- `discover` restates the whole ask concretely, follows the domain's conventions instead of clever readings, thinks every lifecycle through, brings the domain's own open decisions, and ends with a direction on the task path. The picture keeps its size; the content gets sharper.
- `plan-execution` writes a living document: a TL;DR that is the pitch, a change map of what changes where and who owns it, the parts as an index of real work, design rules, ownership, open questions with owners and scope with its history. The pitch box, facts strip and step cards are gone, and small one-person work is sent to `plan-task`.
- `plan-task` publishes a page: outcome, use cases, acceptance criteria, before and after, the new flow, the path with switch, rollback and status per step, side effects, done when per criterion, decisions and out of scope. "One screen" is gone.
- RFC: the executive summary leads with the task, references say where things are.
- Pages and files are named `<topic>_<stage>`.
- New templates: decisions and task plan. Eval cases updated, plus one for reading the situation.

## 1.0.0 (2026-11-28)

First public release.

- Twelve skills: setup-profile, plan, discover, plan-epic, plan-execution, write-tickets, plan-task, self-review, learn-from-review, qa, rollout, status-update.
- Reviewer and fixer agents for self-review.
- Foundation: working principles, planning rules, transition scan, capabilities, profile reference and JSON schema.
- Claude Code adapter.
- Page shell and templates for the picture, RFC, execution plan, QA evidence and tickets.
- 22 eval cases on three fictional stacks, each also run without the plugin for comparison. The release run passed 21 of 22 cases in every run; the remaining one passes under the Sonnet judge the Evals workflow uses.
- CI: plugin validation, profile schema check, generated evals in sync, leak guard over files and history.
- Profile validator takes your own profile: `python3 scripts/validate-profiles.py ~/.config/devloop/profile.yml`.
- Per-project overrides in `.devloop.local.yml`.
