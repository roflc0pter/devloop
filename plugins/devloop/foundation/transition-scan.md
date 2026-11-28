# Transition scan

A quick check, one or two minutes, before `discover`, `plan-epic` or `plan-task` produce anything. One question: **is something here mid-move, and does that change where or how this work happens?**

## Start from what is known

Read the profile's `transitions`. Re-check any entry past its `recheck` date.

## Look for fingerprints

| Where | Signs |
|---|---|
| Code | The same logic in two repos or two modules, dual writes, comments pointing to where the code moved, flags named `migrate`, `legacy`, `v2`, deprecated paths still called |
| Infrastructure | Config for two hosting platforms side by side, two databases, environment variables for both |
| Docs and decisions | Recent decision records, migration RFCs, agent instruction files that mention phases |
| Tracker | Open migration epics, cleanup tickets |
| Chat | Recent threads in the team's channels about "how do we do X now" |

Use only the capabilities the profile has. A missing one is skipped and named in the note, never treated as "nothing found".

## Output: the transition note

Put a short note at the top of the plan:

```
In transition: <what is moving, how far it got, what is half done>
Effect on this plan: <where the work must happen, what to avoid, how verification works now>
```

Build on the target side of a migration, never the side being left. A cross-system read used to bridge a migration is never the target design.

## When it is blurry

Apply the triage test from [planning.md](planning.md). If the unclear part changes where the work happens or how it gets verified, ask now:

> I see logs going to two observability tools, and the new one has no alerts yet. Which one should the rollout watch: the old one, the new one, or both until the move is done?

Otherwise list it as an open point in the note.

## Update the profile

- Treat the profile entries the transition affects as unverified for this run. Never reuse a recipe that may no longer work.
- Propose, as one change with the exact YAML: `unverified_since: <date>` on each affected entry, and a `transitions` entry with `what`, `state`, `affects`, `noted` and `recheck`. Write any of it only after the user's yes.
