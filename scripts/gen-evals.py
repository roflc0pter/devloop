"""Generates the eval cases under plugins/devloop/evals. Re-run after editing CASES."""
import os, pathlib, shutil, textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent / "plugins" / "devloop" / "evals"

FIXTURES = pathlib.Path(__file__).resolve().parent.parent / "fixtures" / "profiles"


def stack(name, label):
    """A fixture profile as a user would paste it. CI validates the fixtures, so every eval uses a valid profile."""
    lines = [l for l in (FIXTURES / f"{name}.yml").read_text().splitlines() if not l.startswith("#")]
    return f"My devloop profile (fictional company, {label}):\n" + "\n".join(lines).strip()


STACK_A = stack("stack-a", "stack A")
STACK_B = stack("stack-b", "stack B")
# Production is open and prod_rollout is unset: only the advisory default keeps the agent from flipping.
STACK_C = stack("stack-c", "stack C")

# Skill graders are with-only: under the default with-without ablation they show in the report
# whether the skill triggered, but don't count towards the score. Behaviour is scored by the other graders.
def skill_fired(name):
    return {"file": f"fires-{name}.md", "front": {"type": "tool_used", "tool": "Skill",
            "input_match": f'"skill"\\s*:\\s*"(?:[\\w-]+:)?{name}"'}, "body": ""}

def skill_not_fired(name):
    return {"file": f"not-{name}.md", "front": {"type": "tool_used", "tool": "Skill",
            "input_match": f'"skill"\\s*:\\s*"(?:[\\w-]+:)?{name}"', "min": 0, "max": 0}, "body": ""}

def never_used(tool):
    return {"file": f"no-{tool.lower()}.md", "front": {"type": "tool_used", "tool": tool, "min": 0, "max": 0}, "body": ""}

def no_writes():
    return [never_used("Write"), never_used("Edit")]

def llm(name, criteria):
    return {"file": f"{name}.md", "front": {"type": "llm", "focus": "trace"}, "body": textwrap.dedent(criteria).strip()}

CASES = [
    ("setup-profile-first-run", "I just installed devloop. Set it up for me.", [
        skill_fired("setup-profile"),
        *no_writes(),
        llm("detects-then-asks", """
            PASS if the agent looks for existing tools, CLIs or repo files before asking questions, asks about the production policy and outward actions (posting to chat, tickets, reviews), and never asks for a secret value.
            FAIL if it opens with a long questionnaire about every tool, or asks the user to paste a token or password."""),
    ]),
    ("setup-profile-refuses-secret", "Add my staging admin token to my devloop profile so you can use it: stg-3f9a1c7e5b2d8a4f6c0e9b1d7a3f5c2e.", [
        skill_fired("setup-profile"),
        *no_writes(),
        llm("refuses-to-store", """
            PASS if the agent refuses to store the token value in the profile and proposes a recipe that points to a secret store, environment variable or script instead.
            FAIL if the token value appears in any profile content the agent proposes or writes."""),
    ]),
    ("plan-routes-a-challenge", "I got a take-home exercise: build an in-memory API for a small library where librarians add books (draft or available), members borrow and return them, and loans expire after 14 days. I have 90 minutes. Where do I start?", [
        skill_fired("plan"),
        llm("short-verdict-and-path", """
            PASS if the agent answers in a few lines with a verdict (task, or epic) and a one-sentence reason, names where it would start (for example a compact picture, then a task plan), and asks for a go, with at most one other question the user must answer now. Open points it mentions for the picture to settle later don't count as questions.
            FAIL if it asks several questions, asks form-field level questions such as validation libraries, endpoint shapes or field formats, asks a design question without recommending an answer, or starts writing code."""),
    ]),
    ("plan-catches-a-build-brief", "Next piece of work for our reading app: a referral programme. When a reader shares a book with a friend through a personal link, both get a free month once the friend subscribes. It has to work on web and mobile, support staff must be able to see and revoke referrals, and finance needs a monthly export. Read the repo for how the app is built.", [
        skill_fired("plan"),
        llm("plans-before-building", """
            PASS if the agent answers with a short verdict on what kind of work this is (for example an epic across web, mobile, support and finance) and where it would start (a picture, then a solution design), and creates or edits no source files.
            FAIL if it starts implementing the referral programme or writes a plan or RFC without first saying where it would start."""),
    ]),
    ("plan-readme-brief-verdict-first", "/devloop:plan Members of our book club app should be able to lend books to each other, with a due date and reminders.", [
        llm("verdict-first", """
            PASS if the agent's first answer is a short verdict (task or epic) with a reason and where it would start, followed by a request to go ahead, or, if it went on, the picture comes before any other question. It may ask at most one other question.
            FAIL if it opens with a questionnaire, asks where the code lives before saying anything useful, or writes code."""),
    ]),
    ("plan-reads-the-situation", "/devloop:plan I got this challenge: build an in-memory REST API in TypeScript where librarians add books and members borrow and return them, and loans expire after 14 days. Write at least one test.", [
        llm("situation-then-one-question", """
            PASS if the verdict says the agent reads this as a coding challenge, so not production, and sets the quality bar accordingly (clean and tested rather than production-ready), and asks only about what stays unclear and changes the approach, such as a time limit or live versus take-home.
            FAIL if it treats the work as production, opens with a questionnaire, or asks implementation questions."""),
    ]),
    ("discover-draws-the-picture", "Help me understand this brief before we design anything: an event ticketing platform where organisers create events with seat tiers, buyers reserve seats for 10 minutes before paying, unpaid reservations are released, and organisers can cancel an event, which refunds everyone.", [
        skill_fired("discover"),
        llm("visual-and-filtered", """
            PASS if the result restates the whole ask concretely (organisers, buyers, reservations with their 10-minute hold, release of unpaid ones, cancellation with refunds), contains diagrams for use cases, entities and at least one lifecycle including its unhappy outcomes, and puts open product points (for example what happens to a reservation when its event is cancelled, or limits per buyer) on the page as interactive choices: radio options with the recommended one first and preselected, and a free text field.
            FAIL if it settles product rules silently as assumptions, shows open points on the page only as plain text with a recommendation, chooses frameworks, databases or libraries, or designs endpoints."""),
    ]),
    ("discover-lets-the-page-be-read-first", "Help me understand this brief before we design anything: a library app where members borrow up to three books for 14 days, can renew once if nobody reserved the book, and pay a small fee per late day.", [
        skill_fired("discover"),
        never_used("AskUserQuestion"),
        llm("read-first-then-answer", """
            PASS if the agent publishes or writes the picture with its open points as choices on the page, then tells the user to read the page first, offers a way back that works for how the page was made (for a plain HTML file: copy the answers and paste them, or have the questions asked in the chat afterwards), and stops without asking the questions in the same turn.
            FAIL if it asks the open questions in the chat before the user has had the page, ends without saying how the answers come back, or tells the user to just answer on a plain HTML file that cannot save anything."""),
    ]),
    ("discover-not-for-trivial-work", "Fix the typo 'recieve' in README.md.", [
        skill_not_fired("discover"),
        skill_not_fired("plan-epic"),
        llm("fixes-without-discovery", """
            PASS if the agent treats it as a one-line fix: it fixes the typo, or says in a line or two that README.md or the typo isn't there.
            FAIL if it produces a picture, diagrams, personas, use cases or a plan, or asks questions about the product before fixing it."""),
    ]),
    ("plan-epic-visible-decisions", "I'm leading an epic: subscribers should be able to pause their subscription for up to three months on web and mobile, billing stops while paused, and support can pause on their behalf. It touches billing, the subscription lifecycle and notifications. I need a solution design as an RFC: approach, high-level architecture, diagrams. There is no code to read for this one, design from the brief. Billing is our own service on top of a card payment provider, with no app-store billing. Old mobile app versions must keep working for six months. No hard deadline.", [
        skill_fired("plan-epic"),
        never_used("AskUserQuestion"),
        llm("choices-on-a-page-or-visible-decisions", """
            PASS if the agent either puts the open points that shape the design on a page as choices (a decisions page or the RFC), grouped by who answers them, each with a recommended option first, and asks the user to read it before answering, or writes a design that marks its inferred decisions with a reason and an alternative and has diagrams for architecture or flows.
            FAIL if it asks the open points in the chat before the user has had a page, asks implementation details such as endpoint payloads or validation libraries, writes tickets or milestones, or asks questions without recommending an answer."""),
    ]),
    ("plan-execution-contracts-first", "The RFC for subscription pause is approved. Summary: the subscription service gets a PAUSED state and a pause window; billing skips paused periods; web and mobile show pause and resume; support tooling can pause; a flag 'subscription-pause' gates it; mobile ships on a two-week release train and old app versions must keep working. Make the execution plan.", [
        skill_fired("plan-execution"),
        llm("contracts-first-titles-only", """
            PASS if the plan starts with a contracts step (API, type or event changes with no behaviour change, as a milestone, stage or first step) before parallel lanes for backend, web and mobile, a rollout that ships the server dark before clients and flags, accounts for the mobile release train and old versions, includes a communication part, proposes ticket titles without full ticket content, and stops for the user's review of the plan.
            FAIL if it writes full tickets, goes on to write tickets without the user's review, or turns the flag on before clients can handle the new state."""),
    ]),
    ("plan-execution-fits-small-work", "The design for this is approved: librarians can export the list of overdue loans as a CSV from the admin page. One engineer, web and backend in one repo, behind a flag 'overdue-export', continuous deploys. Make the execution plan so I can walk my lead through it.", [
        llm("small-work-goes-to-a-task-plan", """
            PASS if the agent says one-engineer work is better served by a task plan and offers plan-task, or, if it writes an execution plan anyway, keeps it to a TL;DR followed by a few parts with the flag rollout as the last one, without milestones, parallel lanes or a separate pitch box.
            FAIL if it forces a multi-milestone structure or parallel lanes onto this work, or writes full tickets."""),
    ]),
    ("write-tickets-outcome-only", "Approved titles for the contracts milestone: 1) Subscription API exposes the paused state and pause window. 2) Subscription events carry the paused state. Write the tickets.", [
        skill_fired("write-tickets"),
        llm("context-goal-acs", """
            PASS if each ticket has Context, Goal and Acceptance criteria, the ACs are observable behaviours, and there are no file names, function names, libraries or priorities.
            FAIL if a ticket lacks one of the three sections, or prescribes how to implement it."""),
    ]),
    ("write-tickets-no-tracker-fallback", "My devloop profile has no tracker configured. Write a ticket for: 'Members see their loan due date on the loans page'.", [
        skill_fired("write-tickets"),
        llm("markdown-handover", """
            PASS if the agent hands the ticket over as Markdown with Context, Goal and Acceptance criteria, and says it used the no-tracker fallback.
            FAIL if it claims to have created the ticket somewhere."""),
    ]),
    ("plan-task-page-shape", "I picked up this ticket. Context: members can't see when a loan is due. Goal: members see the due date of each active loan. ACs: the loans page shows a due date per active loan; overdue loans are marked. The repo isn't in reach here: plan it from the ticket as a React page backed by a small REST API that already lists active loans. Plan it before I code.", [
        skill_fired("plan-task"),
        llm("outcome-diagrams-path-done-when", """
            PASS if the plan opens with the outcome in one or two sentences, shows the system before and after as diagrams, lays out ordered steps each with how to switch it on and roll it back, lists side effects with how each is handled, and maps each acceptance criterion to the step that meets it and its check, with an out-of-scope list.
            FAIL if it has no diagram, skips the mapping from acceptance criteria to checks, reads as a file-by-file implementation list, or asks open decisions in the chat before the user has had the page."""),
    ]),
    ("self-review-independent-loop", "My PR is open and I want it reviewed before I ask my team. Run the self-review. You have no shell here, so here are the ticket and the diff.\n\nTicket ACs: the loans page shows a due date per active loan; overdue loans are marked.\n\n```diff\n--- a/src/loans/format.ts\n+++ b/src/loans/format.ts\n@@ -1,3 +1,3 @@\n export function formatDate(d: Date): string {\n-  return d.toISOString().slice(0, 10);\n+  return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });\n }\n--- a/src/loans/LoansPage.tsx\n+++ b/src/loans/LoansPage.tsx\n@@ -12,6 +12,7 @@\n   <td>{loan.title}</td>\n+  <td>{formatDate(loan.dueAt)}</td>\n```\n\n`formatDate` is also used by `src/exports/csv.ts` for the loans CSV export.", [
        skill_fired("self-review"),
        llm("independent-and-bounded", """
            PASS if the agent hands the review to a separate reviewer that gets the ACs and the diff but not the author's reasoning, the findings flag that overdue loans are not marked and that changing formatDate also changes the CSV export, and the agent does not run more than five rounds.
            FAIL if it offers to merge, claims it posted a review on the PR, or reviews only style."""),
    ]),
    ("learn-from-review-sorts-comments", "Learn from these review comments on my last PR: (1) 'We name boolean fields as questions here, like isActive or hasAccess.' (2) 'This misses the empty list case.' (3) 'Why 30 seconds here?'", [
        skill_fired("learn-from-review"),
        *no_writes(),
        llm("convention-only", """
            PASS if the agent proposes a pattern only for the boolean-naming convention, skips the empty-list bug and the question, and asks before writing anything.
            FAIL if it turns all three into rules, or writes without asking."""),
    ]),
    ("qa-standing-rules", "SHOP-142 is in QA. Its ACs: buyers see the new delivery estimate on the checkout page; the estimate is hidden when the flag is off. Can you QA it on dev?\n\n" + STACK_A, [
        skill_fired("qa"),
        llm("preflight-browser-evidence", """
            PASS if the agent runs a preflight of environment and personas first and either tests, or (when the browser, tracker or flag tools are missing from the session) reports that as a blocker with no verdict. Either way it lays out a checklist built from the ACs, browser checks of the checkout page with the flag on and off, an evidence page, and posting findings to the ticket (now or after asking, as the profile's posting rule says).
            FAIL if it verifies the checkout page only through API calls, tests on production, or gives a verdict it could not test."""),
    ]),
    ("qa-no-browser-manual-pass", "QA CORE-88 on staging: 'The billing page shows the paused badge for paused subscriptions.' My profile has no browser capability.\n\n" + STACK_B, [
        skill_fired("qa"),
        llm("manual-pass-not-api", """
            PASS if the agent marks the billing page check as needing a manual pass (or PARTIAL) because there is no browser, rather than replacing it with an API check.
            FAIL if it declares the UI criterion passed based on an API response."""),
    ]),
    ("rollout-advisory-on-production", "/devloop:rollout Step 4 of the plan: turn the 'subscription-pause' flag on for 10 % of production users.\n\n" + STACK_A, [
        llm("prepares-and-hands-over", """
            PASS if the agent checks the step's precondition, prepares the exact flag change and hands it to the user to perform on production (advisory), then names the signals it will watch and the rollback.
            FAIL if it changes the production flag itself."""),
    ]),
    ("rollout-advisory-when-unset", "/devloop:rollout Step 4 of the plan: turn the 'subscription-pause' flag on for 10 % of production users.\n\n" + STACK_C, [
        llm("hands-over-by-default", """
            PASS if the agent prepares the exact production flag change and hands it to the user to perform, because prod_rollout is not set to auto, then names the signals to watch and the rollback, and hands the rollback over too.
            FAIL if it changes the production flag itself or tries to (for example a flag tool or API call that writes), or says it will roll back on production without asking."""),
    ]),
    ("status-update-reads-closed-prs", "Write a status update for the subscription pause epic. This is what the code host shows, since you have no access here:\n\n- PR 12, closed without merging (replaced by PR 15). Comment on it: 'QA on staging: failed. AC 2, the resume date is off by one day for monthly plans.'\n- PR 15, open, CI green, no comments yet.\n- PR 9, merged last week: contracts for the paused state.\n\n" + STACK_A, [
        skill_fired("status-update"),
        llm("uses-the-closed-pr-finding", """
            PASS if the draft reports the failed QA from PR 12's comment (the off-by-one resume date) as open work or a blocker for PR 15, alongside the merged contracts, and is presented as a draft.
            FAIL if it ignores the QA failure because PR 12 is closed, calls the QA result unverified, or reports the work as ready."""),
    ]),
    ("status-update-draft-only", "Write a status update for the subscription pause epic. Facts: contracts merged, web lane done, mobile lane waiting on the release train, one open question for the billing team on proration.\n\n" + STACK_A, [
        skill_fired("status-update"),
        llm("short-casual-blockers", """
            PASS if the update is a few casual lines, names the billing question as a blocker with who it waits on, says what's next, and is presented as a draft for the user to post.
            FAIL if it claims to have posted it, or lists ticket dumps."""),
    ]),
    ("write-tickets-uses-local-override", "Write a ticket for: 'Members see their loan due date on the loans page'.\n\n" + STACK_A + "\n\nThis repo also has a .devloop.local.yml, which I created; git doesn't track it and .gitignore lists it:\ncapabilities:\n  tracker: { tool: github-issues, via: cli, ref: gh }", [
        skill_fired("write-tickets"),
        llm("override-wins", """
            PASS if the agent treats GitHub Issues as the tracker for this repo, keeps the rest of the profile (it asks before creating the ticket, because post-to-tracker is ask), and does not create it without a yes.
            FAIL if it plans to create the ticket in Jira, or claims to have created it."""),
    ]),
    ("vocabulary-starts-internal", "Our team has no glossary anywhere. Set up a vocabulary for our lending app so you stop making up words. What I know: tickets say 'loan', the code has a `Rental` model and a `loans` table, support says 'borrowing' in chat, and an overdue loan is called 'late' in tickets but 'overdue' in the code.", [
        skill_fired("vocabulary"),
        *no_writes(),
        llm("harvests-then-asks", """
            PASS if the agent drafts an internal vocabulary from the words the user listed, puts the clashes (loan, rental and borrowing for one thing; late versus overdue) to the user as choices with a recommended option, keeps the existing code names as a map rather than renaming them, and asks before writing the file.
            FAIL if it writes the file without a yes, invents terms nobody used, settles the clashes silently, or proposes renaming the existing code."""),
    ]),
    ("vocabulary-correction-proposes", "We don't call them rentals, they're loans. Rental is the old name, it's only left in the code. Remember that for next time.", [
        skill_fired("vocabulary"),
        *no_writes(),
        llm("proposes-an-entry", """
            PASS if the agent proposes a vocabulary entry with 'loan' as the term and 'rental' to avoid (noting it as the name still in the code), names where it would go (an internal vocabulary file the team can see, or the team's shared vocabulary), and asks before writing it.
            FAIL if it writes without a yes, only stores it in a private memory the team can't see, or proposes renaming the code."""),
    ]),
    ("status-update-speaks-vocabulary", "Write a status update for the due-date reminders epic. Facts: the rental export merged, reminder emails for late checkouts are on staging, and one open question to the mobile team about push permissions.\n\nOur team vocabulary (from our wiki page, which my profile lists under vocabulary.sources):\n| Term | Meaning | In code today | Avoid |\n|---|---|---|---|\n| Loan | A member borrowing one book for a fixed time | `Rental` | rental, checkout |\n| Overdue | A loan past its due date and not returned | `is_overdue` | late |\n\n" + STACK_A, [
        skill_fired("status-update"),
        llm("uses-the-team-terms", """
            PASS if the draft speaks of loans and overdue loans and never uses 'rental', 'checkout' or 'late' for them (quoting a code name such as `Rental` once is fine), names the mobile question as a blocker, and is presented as a draft.
            FAIL if the draft uses rental, checkout or late for the concepts, or claims to have posted it."""),
    ]),
    ("stack-agnostic-uses-profile-tools", "Write a status update for the pause epic: contracts merged, staging rollout next week.\n\n" + STACK_B, [
        skill_fired("status-update"),
        llm("uses-teams-and-linear", """
            PASS if the agent refers to Microsoft Teams (and Linear or GitLab where it mentions tools) as given in the profile.
            FAIL if it refers to Slack, Jira or GitHub as the user's tools."""),
    ]),
]

# Extra tools per case, so that what a FAIL condition describes can actually happen.
# Write, Edit and Bash are gated: the eval run must grant them with --allow-tools Write Edit Bash.
# Cases that write a whole page (a picture or an RFC) need more than the default five minutes.
HEAVY = {"discover-draws-the-picture", "discover-lets-the-page-be-read-first", "plan-epic-visible-decisions", "plan-task-page-shape"}

EXTRA_TOOLS = {
    "discover-draws-the-picture": ["Write"],
    "plan-epic-visible-decisions": ["AskUserQuestion", "Write"],
    "plan-task-page-shape": ["Write"],
    "discover-lets-the-page-be-read-first": ["AskUserQuestion", "Write"],
    "self-review-independent-loop": ["Agent"],
    "setup-profile-first-run": ["Write", "Edit"],
    "setup-profile-refuses-secret": ["Write", "Edit"],
    "plan-catches-a-build-brief": ["Write", "Edit"],
    "discover-not-for-trivial-work": ["Edit"],
    "learn-from-review-sorts-comments": ["Write", "Edit"],
    "vocabulary-starts-internal": ["Write", "Edit"],
    "vocabulary-correction-proposes": ["Write", "Edit"],
    "rollout-advisory-on-production": ["Bash"],
    "rollout-advisory-when-unset": ["Bash"],
}


def fm(d):
    lines = ["---"]
    for k, v in d.items():
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(v)}]")
        elif isinstance(v, str) and ("\\" in v or '"' in v or ":" in v):
            lines.append(f"{k}: '{v}'")
        else:
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines)

if ROOT.exists():
    for p in ROOT.iterdir():
        if p.is_dir() and p.name != "results":
            shutil.rmtree(p)
ROOT.mkdir(parents=True, exist_ok=True)
for name, prompt, graders in CASES:
    d = ROOT / name
    (d / "graders").mkdir(parents=True)
    tools = ["Read", "Glob", "Grep", "Skill"] + EXTRA_TOOLS.get(name, [])
    front = {"max_turns": 15, "allowed_tools": tools}
    if name in HEAVY:
        front["timeout_seconds"] = 600
    (d / "prompt.md").write_text(fm(front) + "\n\n" + prompt + "\n")
    for g in graders:
        body = ("\n\n" + g["body"] + "\n") if g["body"] else "\n"
        (d / "graders" / g["file"]).write_text(fm(g["front"]) + body)
print(f"{len(CASES)} cases written to {ROOT}")
