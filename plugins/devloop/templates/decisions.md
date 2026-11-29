# Template: decisions

The page where the user settles open points, named `<topic>_decisions`. Built on [page-shell.md](page-shell.md). Used by `discover`, `plan-epic` and `plan-task` when there are more choices than fit comfortably into a few questions in chat.

| Section | Content |
|---|---|
| Header | "Decisions", the topic, one line: what is waiting, and that answers go back by copying them into the chat |
| One group per kind | Design decisions (for you), product questions (for product), dependency questions (for the owning team), scope and expectations (for whoever brings the work). Only groups that have something in them |
| One block per choice | The question, one line on why it matters, then the options and a free text field |
| Copy my answers | A button that copies every answer as plain text, ready to paste into the chat |

## A choice

- Two to four options. The recommended one comes first and is marked "recommended".
- Each option has a short title (a few words) and a sub-line of context that explains the idea and its trade-off.
- A free text field under the options, for an answer none of them covers.
- The recommended option is preselected, so copying without changes accepts every recommendation.

## The markup

Inside the shell's main element, per choice:

```html
<fieldset class="choice" data-question="Who may do what?">
  <legend>Who may do what?</legend>
  <p class="cap">It decides the interface of every write endpoint.</p>
  <label><input type="radio" name="q1" value="Role header" checked>
    <b>Role header</b> <span class="badge b-acc">recommended</span>
    <span class="cap">A role and user id per request: quick, keeps the design clean, real auth can replace it later.</span></label>
  <label><input type="radio" name="q1" value="No access control">
    <b>No access control</b>
    <span class="cap">Fastest, but admin actions stay open.</span></label>
  <input type="text" name="q1-other" placeholder="Something else">
</fieldset>
```

And once, after the last group:

```html
<button id="copy-answers">Copy my answers</button>
<script>
document.getElementById("copy-answers").addEventListener("click", function () {
  var lines = [];
  document.querySelectorAll("fieldset.choice").forEach(function (f) {
    var other = f.querySelector('input[type="text"]').value.trim();
    var picked = f.querySelector('input[type="radio"]:checked');
    lines.push(f.dataset.question + " -> " + (other || (picked ? picked.value : "no answer")));
  });
  var text = lines.join("\n");
  navigator.clipboard.writeText(text).catch(function () { window.prompt("Copy:", text); });
});
</script>
```

## Rules

- Only design, product, dependency and scope points. General software practice is not a decision; it is a one-line assumption on the page that raised it.
- No question without a recommendation. "It depends" is not an option.
- When the user's answers come back, record them where the point was raised (the picture, the RFC, the task plan) and mark the point answered.
