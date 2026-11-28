# The profile

One personal file that tells every skill about the user's tools, access, preferences and what has been learned on the job. It never leaves the user's machine and never holds a secret value.

## Where it lives

| File | Purpose |
|---|---|
| `~/.config/devloop/profile.yml` | The user's profile |
| `<repo>/.devloop.local.yml` | Optional per-project override, merged on top one level deep: an entry in the override (a capability, an environment, a credential) replaces the same entry in the profile, a scalar section replaces the profile's, and everything else is kept. Must be gitignored |

Read both at the start of a skill. Keys in the project file win. If neither exists, suggest `setup-profile` once and continue with fallbacks.

The machine-checkable shape is [profile.schema.json](profile.schema.json). A full example is [../examples/profile.example.yml](../examples/profile.example.yml).

## Sections

| Section | Holds | Read by |
|---|---|---|
| `version` | Schema version, currently `1` | Every skill |
| `capabilities` | Which tool backs each capability, see [capabilities.md](capabilities.md) | Every skill |
| `environments` | Access ceiling per environment: `free`, `ask`, `read-only`, `never` | qa, rollout, plan-task |
| `credentials` | Where each secret lives and how to mint it, with policy per environment | qa, rollout, self-review |
| `personas` | Test users by role, resolved through credentials | qa |
| `actions` | Outward actions and their policy | Every skill |
| `preferences` | Stack, architecture, principles, quality bar, writing style, path choices | start, discover, plan-epic, plan-execution, plan-task |
| `review` | Rubric files, learned review patterns, reviewer model, round cap | self-review, learn-from-review |
| `release` | Release cycle per repo or app, adoption lag, support floor | plan-epic, plan-execution, rollout |
| `flags` | Flag tool, how to read and flip, policy per environment, targeting | plan-execution, rollout, qa |
| `observability` | How to query, which dashboards exist | rollout, qa |
| `communication` | Teams, channels, epic channel lookup and naming, status cadence | plan-execution, status-update |
| `transitions` | Migrations in flight, what they affect, when to re-check | discover, plan-epic, plan-task |
| `notes` | Gotchas learned per environment | qa, rollout |

## Policies

Three values everywhere a policy appears:

| Policy | Meaning |
|---|---|
| `auto` | Do it without asking |
| `ask` | Ask every time, with the exact action shown |
| `never` | Don't do it, and don't offer to |

`draft-only` works for any posting action: prepare the message, the comment or the ticket, never send it. It is the suggested default for chat.

Defaults when a policy is missing: reading is `auto` on non-production environments and `ask` on production; every outward action is `ask`; `merge-pr` is `never`.

## Credentials hold recipes, never values

```yaml
credentials:
  staging-admin-token:
    how: "scripts/mint-token.sh staging admin"   # or keychain:<item>, op://vault/item, env:VAR
    scope: staging
    policy: ask
```

- No field anywhere in the profile holds a secret. If a user pastes one, refuse to store it and suggest a secret store.
- A shared test fixture that the team treats as public (a seeded test account on a dev environment) may be stored when the user explicitly marks it `secret: false`.

## Learning

Entries are added only through propose-then-confirm:

1. A skill hits a gap (no recipe, no channel, no policy).
2. It asks the user once and does the step with their help.
3. It proposes the entry, showing the exact YAML.
4. It writes only after a yes.

Entries carry two optional fields:

- `learned: <date>`: when it was added.
- `unverified_since: <date>`: set by the transition scan when a migration may have broken it. A skill that meets an unverified entry checks it before relying on it, and asks if the check fails.

## Upgrades

When `version` is older than the plugin expects, read it anyway, and offer `setup-profile` to upgrade it. Never rewrite the file silently.
