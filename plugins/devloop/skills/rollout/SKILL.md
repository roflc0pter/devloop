---
name: rollout
description: Executes the rollout plan from an execution plan step by step, preparing each flag change or release, checking preconditions, watching the signals named in the plan, and recommending go, hold or rollback. On production it is advisory unless the user's profile explicitly allows otherwise. Use when the user wants to roll out a feature, take the next rollout step, ramp a flag, or check whether it is safe to continue.
argument-hint: "<link to the execution plan> [step]"
disable-model-invocation: true
---

# Roll out

Goal: each step happens on purpose, with its precondition checked, its signals watched and a rollback ready.

Read first: [principles.md](../../foundation/principles.md), the rollout section of the execution plan, and the profile's `flags`, `release`, `environments`, `observability`, `notes`.

## 1. Where are we

- Read the plan's rollout table. Find the current step from behaviour, not from memory: what is deployed (via `hosting`), what each flag evaluates to (via `flags`), which client versions are out (via `release` notes or store data the user has).
- Report it in one line: "Step 2 of 5: backend live and dark, app release with the new fields at 34 % adoption."

## 2. Check the precondition

Each step's precondition from the plan. Unmet: say which and stop. Never skip a step because it "looks fine".

## 3. Prepare the step

Show exactly what will change: the flag, its targeting before and after, the environment.

| Environment policy | What happens |
|---|---|
| `auto` | Do it, then report |
| `ask` | Show it, do it after a yes |
| Production with `prod_rollout: advisory` (the default) | Prepare it and hand it to the user to perform; continue once they confirm |
| `never` | Hand it to the user |

## 4. Watch

For the window the plan names (or 15 minutes when it doesn't), check the signals: error rates, latency, the domain metrics the plan lists, crash rate per client version. Compare with the same window before the step.

Remember that flag changes take time to reach running services; read the profile `notes` for how long.

## 5. Decide

| Signals | Recommendation |
|---|---|
| Within normal range | Go: the step is done, name the next one and when it can start |
| Unclear or not enough traffic yet | Hold: say what to wait for |
| Worse | Roll back now, using the step's rollback. Ask first unless the policy is `auto` |

Report the step, the signals with numbers and where they came from, and the recommendation. Suggest a `status-update` at milestone boundaries.

## 6. Cleanup

When the last step has been stable for the plan's period and old clients are below the support floor, point to the cleanup tickets. Removing flags and old paths is part of finishing.
