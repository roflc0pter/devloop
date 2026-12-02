# The profile

One personal file that tells every skill about the user's tools, access, preferences and what has been learned on the job. It never leaves the user's machine and never holds a secret value.

## Where it lives

| File | Purpose |
|---|---|
| `~/.config/devloop/profile.yml` | The user's profile |
| `<repo>/.devloop.local.yml` | Optional per-project override, merged on top one level deep: an entry in the override (a capability, an environment, a credential) replaces the same entry in the profile, a scalar section replaces the profile's, and everything else is kept. `version` is optional here. Must be gitignored |

Read both at the start of a skill. Keys in the project file win. If neither exists, suggest `setup-profile` once and continue with fallbacks.

Use the project file only when the repo doesn't track it. A tracked one came with the repo, not from the user: ignore it, say so, and suggest moving the entries the user wants into the profile.

The machine-checkable shape is [profile.schema.json](profile.schema.json). A full example is [../examples/profile.example.yml](../examples/profile.example.yml).

## Sections

| Section | Holds | Read by |
|---|---|---|
| `version` | Schema version, currently `1` | Every skill |
| `capabilities` | Which tool backs each capability, see [capabilities.md](capabilities.md) | Every skill |
| `environments` | Access ceiling per environment: `free`, `ask`, `read-only`, `never` | qa, rollout, plan-task |
| `credentials` | Where each secret lives, how to mint it, the environment it is scoped to and its policy | qa, rollout, self-review |
| `personas` | Test users by role, resolved through credentials | qa |
| `actions` | Outward actions and their policy, see [Actions](#actions) | Every skill |
| `preferences` | Stack, architecture, principles, quality bar, writing style, path choices | plan, discover, plan-epic, plan-execution, plan-task |
| `review` | Rubric files, learned review patterns, round cap | self-review, learn-from-review |
| `vocabulary` | Shared vocabularies the team keeps, and the path to the internal one, see [vocabulary.md](vocabulary.md) | Every skill that writes for people |
| `release` | Release cycle per repo or app, adoption lag, support floor | plan-epic, plan-execution, rollout |
| `flags` | Flag tool, how to read and flip, policy per environment, targeting | plan-execution, rollout, qa |
| `observability` | How to query, which dashboards exist | rollout, qa |
| `communication` | Teams, channels, epic channel naming, status cadence | plan-execution, status-update |
| `transitions` | Migrations in flight, what they affect, when to re-check | discover, plan-epic, plan-task |
| `notes` | Gotchas learned per environment | qa, rollout |

## Policies

Three values everywhere a policy appears:

| Policy | Meaning |
|---|---|
| `auto` | Do it without asking |
| `ask` | Ask every time, with the exact action shown |
| `never` | Don't do it, and don't offer to |

`draft-only` works for any posting action: prepare the message, the comment or the ticket, never send it. `setup-profile` suggests it for chat; when the profile sets nothing, posting is `ask` like every outward action.

Defaults when a policy is missing: reading is `auto` on non-production environments and `ask` on production; every outward action is `ask`; `merge-pr` is `never`; `flags.prod_rollout` is `advisory`.

## Actions

`actions` accepts these names and no others:

| Action | What it covers | Policies |
|---|---|---|
| `post-to-chat` | Status updates and other posts to chat channels | `auto`, `ask`, `never`, `draft-only` |
| `post-to-tracker` | Creating and editing tickets, comments and checklists | `auto`, `ask`, `never`, `draft-only` |
| `post-pr-review` | Posting review findings on a PR, replying to them and resolving them | `auto`, `ask`, `never`, `draft-only` |
| `push-to-pr` | Pushing review fixes to the PR branch | `auto`, `ask`, `never` |
| `create-channel` | Creating an epic channel | `auto`, `ask`, `never` |
| `update-vocabulary` | Commenting on or editing a shared vocabulary, following its own change process. The internal vocabulary is written after a yes, like any learned entry | `auto`, `ask`, `never`, `draft-only` |
| `merge-pr` | Merging a pull request. No skill merges, so leave it at `never` | `auto`, `ask`, `never` |

When more than one policy covers an action, the strictest wins. For a flag change or rollback that means the strictest of `environments.<env>.access`, `environments.<env>.writes` and `flags.policy.<env>`. On production a skill acts itself only when `flags.prod_rollout` is `auto` and every other policy that applies allows it; otherwise it prepares the change and hands it to the user.

## Credentials hold recipes, never values

```yaml
credentials:
  staging-admin-token:
    how: "scripts/mint-token.sh staging admin"   # or keychain:<item>, op://vault/item, env:VAR
    scope: staging
    policy: ask
```

- No field anywhere in the profile holds a secret, including a shared test password the team treats as public. If a user pastes one, refuse to store it and suggest a secret store.

## Learning

Entries are added only through propose-then-confirm:

1. A skill hits a gap (no recipe, no channel, no policy).
2. It asks the user once and does the step with their help.
3. It proposes the entry, showing the exact YAML.
4. It writes only after a yes.

Every entry under `capabilities`, `environments`, `credentials`, `personas`, `release`, `vocabulary.sources` and `communication.teams`, and the `flags`, `observability` and `communication.epic_channel` sections, can carry two optional fields:

- `learned: <date>`: when it was added.
- `unverified_since: <date>`: proposed by the transition scan when a migration may have broken it, and written after a yes like any other entry. A skill that meets an unverified entry checks it before relying on it, and asks if the check fails.

## Upgrades

When `version` is older than the plugin expects, read it anyway, and offer `setup-profile` to upgrade it. Never rewrite the file silently.

When `version` is newer than the plugin knows, the profile was written by a later release. Use the sections this release understands, say once that the plugin is older than the profile and suggest updating it, and never downgrade or rewrite the file.
