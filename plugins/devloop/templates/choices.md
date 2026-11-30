# Template: choices

How open points appear on a page: as choices the user answers right there, not as plain text. Used wherever a page raises open points: the picture (open points and direction), the RFC (open questions), the task plan (open decisions), and the `<topic>_decisions` page when points have to be settled before the page that will hold them exists.

The [page shell](page-shell.md) already styles choices and adds the answer bar as soon as a page holds one. Published as an artifact that keeps data (the agent adapter says how), every pick is saved as the user makes it, in the `answers` collection, one document per choice: the question and the `answer` (the free text when there is any, otherwise the chosen option), plus the option and the free text on their own. The user comes back and says they answered; the agent reads the answers from there. A "Copy my answers" button takes them back to the chat as pasted text: in a plain HTML file, which has no store, and for anyone who can view the page but not save on it.

## A choice

- The question as the legend, and one line on why it matters.
- Two to four options. The recommended one comes first, is marked "recommended" and is preselected, so copying without changes accepts every recommendation.
- Each option has a short title (a few words) and a sub-line of context that explains the idea and its trade-off.
- A free text field under the options, for an answer none of them covers.
- Grouped by who answers: design decisions (for you), product questions (for product), dependency questions (for the owning team), scope and expectations (for whoever brings the work). Only groups that have something in them.

## The markup

Per choice, inside the section that raises it. Give every choice its own `name`, in letters, digits and hyphens: it is also where the answer is stored.

```html
<fieldset class="choice" data-question="Who may do what?">
  <legend>Who may do what?</legend>
  <p class="cap">It decides the interface of every write endpoint.</p>
  <label><input type="radio" name="q1" value="Role header" checked>
    <span><b>Role header</b> <span class="badge b-acc">recommended</span>
    <span class="cap">A role and user id per request: quick, keeps the design clean, real auth can replace it later.</span></span></label>
  <label><input type="radio" name="q1" value="No access control">
    <span><b>No access control</b>
    <span class="cap">Fastest, but admin actions stay open.</span></span></label>
  <input type="text" name="q1-other" placeholder="Something else">
</fieldset>
```

No button and no script per page: the shell adds them.

## Rules

- An open point is never plain text with "Recommended:" in front of it. It is a choice the user can click.
- Only design, product, dependency and scope points. General software practice is not a choice; it is a one-line assumption on the page that raised it.
- No question without a recommendation. "It depends" is not an option.
- Give each choice a name that stays with its question: a saved answer is shown again only while its question reads the same.
- A choice with no saved answer is not answered yet, even though its recommendation is preselected; the bar's "Confirm the rest as shown" saves those too.
- When the answers come back, record each one where the point was raised, replace the choice with the decision and its reason, and republish the page.
