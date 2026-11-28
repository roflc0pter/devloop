# Contributing

Thanks for wanting to help. A few rules keep devloop useful for everyone.

## Before you open a pull request

- Read the [contributor agreement](CLA.md) and confirm it in your first PR.
- Skills name capabilities, never products. "Post to the chat capability", not "post to Slack". Product names belong in profiles and examples only.
- No company, person, account or environment detail. Examples use fictional names and `.example` domains.
- Keep skill files short and plain. Lead with the outcome, no walls of text.
- If you change a skill's description or behaviour, update its eval cases in `scripts/gen-evals.py` and regenerate them with `python3 scripts/gen-evals.py`.

## Checks

CI runs:

- `claude plugin validate . --strict` and `claude plugin validate plugins/devloop --strict`
- `python3 scripts/validate-profiles.py` (needs `pyyaml` and `jsonschema`)
- `python3 scripts/gen-evals.py` followed by a diff, so the committed eval cases match the generator
- `scripts/leak-guard.sh --history` against the maintainer's private denylist. It is skipped on pull requests from forks, which get no secrets, and runs on `main` after merge

Evals cost model usage, so they run on demand only: the "Evals" workflow (with an `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN` secret), or `claude plugin eval plugins/devloop --allow-tools Write Edit Bash` locally. The grant lets the cases that check "never writes without a yes" or "never flips production itself" observe a violation.

The workflow defaults to a quick check: one run per case and no baseline without the plugin, about 4 to 5 USD of usage for all cases. Before a release, choose three runs and the baseline (about 26 USD). With a `CLAUDE_CODE_OAUTH_TOKEN` the usage counts against that Claude plan instead of being billed per token.

To check your own profile against the schema: `python3 scripts/validate-profiles.py ~/.config/devloop/profile.yml`.

## Adding an agent adapter

Copy `plugins/devloop/adapters/claude-code.md`, keep the same table of neutral steps, and fill in how your agent does each one. Skills must not change.
