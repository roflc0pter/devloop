# Changelog

## 1.0.0 (unreleased)

First public release.

- Twelve skills: setup-profile, start, discover, plan-epic, plan-execution, write-tickets, plan-task, self-review, learn-from-review, qa, rollout, status-update.
- Reviewer and fixer agents for self-review.
- Foundation: working principles, planning rules, transition scan, capabilities, profile reference and JSON schema.
- Claude Code adapter.
- Page shell and templates for the picture, RFC, execution plan, QA evidence and tickets.
- 22 eval cases on three fictional stacks, each also run without the plugin for comparison.
- CI: plugin validation, profile schema check, generated evals in sync, leak guard over files and history.
- Profile validator takes your own profile: `python3 scripts/validate-profiles.py ~/.config/devloop/profile.yml`.
- Per-project overrides in `.devloop.local.yml`.
