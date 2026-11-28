---
name: rollout
description: Executes the rollout plan from an execution plan step by step, preparing each flag change or release, checking preconditions, watching the signals named in the plan, and recommending go, hold or rollback. On production it is advisory unless the user's profile explicitly allows otherwise. Use when the user wants to roll out a feature, take the next rollout step, ramp a flag, or check whether it is safe to continue.
argument-hint: "<link to the execution plan> [step]"
disable-model-invocation: true
---

# Roll out

Goal: each step happens on purpose, with its precondition checked, its signals watched and a rollback ready.

Read first: [principles.md](../../foundation/principles.md), the rollout section of the execution plan, and the profile's `flags`, `release`, `environments`, `observability`, `notes`. A missing `flags`, `hosting` or `observability` capability uses its fallback from [capabilities.md](../../foundation/capabilities.md).

## 1. Where are we

- Read the plan's rollout table. Find the current step from behaviour, not from memory: what is deployed (via `hosting`), what each flag evaluates to (via `flags`), which client versions are out (via `release` notes or store data the user has).
- Report it in one line: "Step 2 of 5: backend live and dark, app release with the new fields at 34 % adoption."

## 2. Check the precondition

Each step's precondition from the plan. Unmet: say which and stop. Never skip a step because it "looks fine".

## 3. Prepare the step

Show exactly what will change: the flag, its targeting before and after, the environment.

The step's policy is the strictest of `environments.<env>.access`, `environments.<env>.writes` and `flags.policy.<env>` (see [profile-schema.md](../../foundation/profile-schema.md)). Use the first row that matches:

| When | What happens |
|---|---|
| Production, unless `flags.prod_rollout` is `auto` (unset means `advisory`) | Prepare it and hand it to the user to perform; continue once they confirm |
| `never` or `read-only` | Hand it to the user |
| `ask`, or no policy set | Show it, do it after a yes |
| `auto` or `free` | Do it through `flags`, then report. No `flags` capability: hand it to the user |

## 4. Watch

For the window the plan names (or 15 minutes when it doesn't), check the signals: error rates, latency, the domain metrics the plan lists, crash rate per client version. Compare with the same window before the step. No `observability` capability: name each query or dashboard and ask the user to run it and report the numbers.

Remember that flag changes take time to reach running services; read the profile `notes` for how long.

## 5. Decide

| Signals | Recommendation |
|---|---|
| Within normal range | Go: the step is done, name the next one and when it can start |
| Unclear or not enough traffic yet | Hold: say what to wait for |
| Worse | Roll back now, using the step's rollback, under the same table as the step: on production hand it over unless `prod_rollout` is `auto`, and ask first unless the policy is `auto` |

Report the step, the signals with numbers and where they came from, and the recommendation. Suggest a `status-update` at milestone boundaries.

## 6. Cleanup

When the last step has been stable for the plan's period and old clients are below the support floor, point to the cleanup tickets. Removing flags and old paths is part of finishing.
