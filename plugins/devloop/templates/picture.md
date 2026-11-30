# Template: the picture

The discovery page, named `<topic>_discovery`. Built on [page-shell.md](page-shell.md). It is about the problem, not the solution, and it reads in two halves: first the product, then the technical view. A reader who stops after the product half understands what the work is about; the technical half shows where it lands in the system today.

## Product

| Section | Content | Size |
|---|---|---|
| Header | "Discovery · the picture", a heading, one line on what the page is for | 3 lines |
| The ask | The whole ask restated in plain words: what each persona can do, the capabilities required, constraints as users notice them ("older app versions keep working"), the acceptance criteria. Every line of the brief maps here or to a section below | Complete, never abstract |
| Who does what | One use case diagram: a stick figure per persona, their use cases as ovals beside them, inside the system boundary. New or changed use cases marked. Markup below | One diagram |
| How it moves | The lifecycle of the main thing as a state diagram: its main states in plain words, including how it ends badly. A second one only when another thing has a lifecycle the reader must understand | One, at most two |
| Rules | What the business says must hold, from the brief and the domain's conventions, in business words | Short lists |
| Open points | Product questions, then scope and expectations, as choices ([choices.md](choices.md)). The ones that shape the solution, the architecture or the current codebase come first | About five to eight |

## Technical view

Opens with a divider, so the change of perspective is visible: "Technical view: where this lands today".

| Section | Content | Size |
|---|---|---|
| Transition note | Only when the transition scan found something: what is mid-move, which side is the target, what that means for this work | A few lines |
| What it touches today | For an existing system: what the change is tied to today, as one small diagram, with counts where they help ("read in about 17 places") | One diagram |
| Domain model | Entity-relation diagram of domain entities and their relations, no columns. Today and target side by side only when the change alters the model | One, or two side by side |
| For the design stage | Design and dependency points noticed along the way, one line each. Not asked yet; `plan-epic` or `plan-task` picks them up | Short list |

## Closing

| Section | Content |
|---|---|
| Assumed | General software practice only, one line each |
| Words used here | Glossary of domain terms a newcomer would trip on |

## Who does what: the markup

```html
<div class="usecases">
  <div class="cap">Ticketing</div>
  <div class="uc-row"><div class="actor">Organiser</div>
    <div class="uc-list"><span class="uc">Create an event</span><span class="uc new">Cancel an event</span></div></div>
  <div class="uc-row"><div class="actor">Buyer</div>
    <div class="uc-list"><span class="uc">Reserve seats</span><span class="uc">Pay</span><span class="uc new">Get a refund</span></div></div>
</div>
<div class="legend"><span class="badge b-acc">exists today</span><span class="badge b-warn">new or changed</span></div>
```

`uc` is a use case, `uc new` new or changed by this work, `uc gone` one that goes away. The `cap` line names the system boundary. Leave the legend out for a new product.

## Size

At most five diagrams on the whole page. The product half reads in a few minutes; at the bottom the reader thinks "I hope that's all", and it is. When there is more to say, make the content sharper, not the page longer: fewer boxes per diagram, fewer states, fewer questions.

## Rules

- The product half has no technical words: no services, modules, tables, events or APIs. A product manager reads it without asking what a word means.
- No solution in the picture: no endpoints, libraries, frameworks or stack choices, no sequence diagrams between systems. Those belong to the RFC and the task plan.
- State diagrams show the states a person would name, not every technical transition. No choice nodes, no notes inside the diagram.
- An entity diagram shows domain entities and relations, not columns. Add a key attribute only when it explains a relation.
- Open points are about the problem: what the product should do, not how to build it. Detail questions (an exact threshold, a fee, a label) wait for the stage that needs them.
- A product or scope point is never filed as an assumption, and never shown as plain text with a recommendation: it is a choice the user can click.
- A question that reads like a form field ("what is the max length?") does not belong here.
