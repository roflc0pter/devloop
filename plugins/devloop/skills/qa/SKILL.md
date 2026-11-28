---
name: qa
description: Runs QA on a ticket or change in a test environment and answers one question, is this ready to ship. Settles the checklist from the acceptance criteria, reads the diff for blast radius, tests customer-facing flows in a real browser, automates everything around them, collects evidence into a published page and posts findings to the ticket. Use when a ticket lands in QA, the user asks to QA, verify or test a change on an environment, or wants an evidence page for a change.
argument-hint: "<ticket link>"
---

# QA

Goal: a verdict on every criterion, backed by evidence anyone can click through, and the things nobody thought to check.

Read first: [principles.md](../../foundation/principles.md), the template [qa-evidence.md](../../templates/qa-evidence.md), and the profile's `environments`, `personas`, `credentials`, `flags`, `observability`, `notes`, `actions`.

## Standing rules

1. **Customer-facing surfaces are checked in a real browser, before and after.** The question is whether the user gets what they got before: same totals, same dates, same buttons, same things visible. An API call skips the client, its permissions and its rendering, so it can't answer that. No browser capability: mark those checks as needing a manual pass.
2. **Everything around the flow is automated.** Setup, data, flag reads, logs, metrics. Automate the setup, perform the flow, never the reverse.
3. **Three inputs, all from the ticket:** the checklist, the acceptance criteria, the goal. Every criterion gets a verdict. The checklist is a floor, not a ceiling.
4. **The diff tells you what the criteria can't.** Shared helpers that gained a branch, payloads that changed shape, a table written from somewhere new and everything that reads it. Name the flow that would notice each one, and test it.
5. **Regress the state matrix**, guided by the diff: the cases the ticket claims not to touch, the repeated request, validation deliberately left in place.
6. **State comes from behaviour, not configuration.** A flag's config and what the running service evaluates can disagree. Do something, observe which path ran, record that as evidence.
7. **Test environment only**, unless the user says otherwise. The verdict answers "ready to ship". Criteria about staging or production rollout are noted, never block the verdict.
8. **Personas from the profile.** Use the personas a human tester would use, never automation or CI accounts.

## 1. Preflight, in one go

Prove before testing: the environment answers, each persona can log in or get a token, flags read as expected. One combined check, not a dozen. A failing preflight is a blocker to report, not something to work around silently. Tokens expire mid-run; re-mint through the credential recipe.

When the preflight fails, still settle the checklist (step 2) and lay out the run you will do once the blocker is gone: the checks with their evidence (browser for what users see), the evidence page, and where the findings go (the ticket, following `actions.post-to-tracker`). Give no verdict.

## 2. Settle the checklist

- Find it where the tracker keeps it. If it exists but can't be read through the tracker capability, ask the user to paste it.
- If there is none, write one from the ACs, the goal and the diff: one atomic check per line, grouped, each naming its evidence source. Say that you wrote it, and store it where the tracker keeps checklists, following `actions.post-to-tracker`. With `draft-only` or `never`, hand it to the user instead.

## 3. Test

- Fresh test data per run. If the data breaks in a way unrelated to the change, retry on fresh data before calling it a finding.
- Capture evidence as you go: screenshots, responses, log lines, query results.
- Note what you change (flags, settings, data) so you can put it back.

## 4. Verdict and evidence

- Build the evidence page from the template and publish it.
- Put back every config you changed. Configs the ticket itself changes stay as the ticket wants them.
- Post to the ticket (follows `actions.post-to-tracker`; with `draft-only` or `never`, hand the comment to the user): verdict, one line per criterion, findings with steps to reproduce, the evidence link on the last line. It must read well without the page.
- Findings only. No to-do lists for the developer, no account of tooling trouble. A tooling problem that blocked a check is reported to the user as a blocker, not recorded on the ticket.

| Verdict | When |
|---|---|
| PASSED | Every criterion verified, no blocking finding |
| FAILED | A criterion fails or a blocking finding |
| BLOCKED | A criterion couldn't be reached; say what blocked it |
| PARTIAL | Some checks need a manual pass (for example, no browser) |

## 5. Learn

Keep a short log of surprises during the run (an environment quirk, a recipe that changed, a trap). At the end, propose profile `notes` entries for the ones worth keeping, and write them after a yes.
