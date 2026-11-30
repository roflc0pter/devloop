---
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill, AskUserQuestion, Write]
timeout_seconds: 600
---

I'm leading an epic: subscribers should be able to pause their subscription for up to three months on web and mobile, billing stops while paused, and support can pause on their behalf. It touches billing, the subscription lifecycle and notifications. I need a solution design as an RFC: approach, high-level architecture, diagrams. There is no code to read for this one, design from the brief. Billing is our own service on top of a card payment provider, with no app-store billing. Old mobile app versions must keep working for six months. No hard deadline.
