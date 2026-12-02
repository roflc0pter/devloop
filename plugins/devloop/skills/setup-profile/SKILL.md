---
name: setup-profile
description: Creates or updates the user's devloop profile, the local file that tells every devloop skill which tools back chat, tracker, code host, hosting, flags and observability, how credentials are fetched, what the agent may touch per environment, and the user's preferences. Detects most of it and asks only for the rest. Use on first use of devloop, when the user says "set up devloop", when a skill reports a missing profile, or to upgrade an old profile version.
argument-hint: "[update | upgrade]"
---

# Set up the profile

Goal: a working profile in one short session, with as few questions as possible.

Read first: [profile-schema.md](../../foundation/profile-schema.md), [capabilities.md](../../foundation/capabilities.md), [principles.md](../../foundation/principles.md). The full example is [profile.example.yml](../../examples/profile.example.yml).

## 1. Find what exists

- Read `~/.config/devloop/profile.yml` and `<repo>/.devloop.local.yml` if present.
- Existing profile with an older `version`: show what changes, upgrade only after a yes.
- Existing profile, argument `update`: go to step 5 for the sections the user names.

## 2. Detect, don't ask

Collect evidence before asking anything:

| Look at | Tells you |
|---|---|
| Connected MCP servers and their tool names | chat, tracker, docs, observability, flags, browser, publish |
| CLIs on the PATH (`gh`, `glab`, `kubectl`, `aws`, `gcloud`, `flyctl`, `vercel`, `heroku`, `op`, `vault`, `psql`, `mysql`, observability CLIs) | code-host, hosting, secrets, data-access |
| Repo files: Helm charts, `Dockerfile`, `fly.toml`, `vercel.json`, `Procfile`, Terraform, CI workflows, `.nvmrc`, package manifests | hosting, release cycle, stack |
| Agent instruction files (`AGENTS.md`, `CLAUDE.md`), decision records, review checklists | preferences, review rubric |
| Glossary files in the repo, `.devloop/vocabulary.md`, glossary or vocabulary pages the `docs` capability finds | vocabulary |
| Git remote | code-host |

Never read secret values while detecting. Note where secrets live, not what they are.

## 3. Show the draft

Present the detected profile as YAML, grouped by section, with each detected value marked "detected from …". Then list what is still unknown.

## 4. Ask only the unknowns

One batch, plain language, each with a suggested answer. Always include these two, because they set the agent's limits and can't be detected:

1. **Production policy:** "On production, should I only read and prepare steps for you (suggested), or may I act where you allow it?" Sets `environments.production` and `flags.prod_rollout`.
2. **Outward actions:** "Posting to chat: draft only (suggested), ask each time, or post on its own? Posting reviews and tickets, and pushing review fixes: ask or auto?" Sets `actions`.

When no vocabulary turned up, add one question: "Does your team keep a glossary or vocabulary somewhere? A link is enough. If not, I can start an internal one with `vocabulary` (suggested)."

Skip any section the user doesn't use. An empty section is fine; skills fall back.

## 5. Write

- Show the final YAML. Write after a yes.
- Write the personal profile to `~/.config/devloop/profile.yml`.
- If the user wants project overrides, write `.devloop.local.yml` and make sure it is in `.gitignore` before writing.
- If any value looks like a secret (long random string, token prefix, password), refuse to store it and suggest a secret store with the matching `how:` recipe.

## 6. After setup

Say in one line which skills are fully supported and which will fall back (for example "no flags tool: rollout will prepare steps for you to run").

## Later

Other skills extend the profile through propose-then-confirm. This skill is also how a user reviews or prunes it: on `update`, list entries marked `unverified_since` first.
