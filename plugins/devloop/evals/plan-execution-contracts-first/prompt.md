---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
---

The RFC for subscription pause is approved. Summary: the subscription service gets a PAUSED state and a pause window; billing skips paused periods; web and mobile show pause and resume; support tooling can pause; a flag 'subscription-pause' gates it; mobile ships on a two-week release train and old app versions must keep working. Make the execution plan.
