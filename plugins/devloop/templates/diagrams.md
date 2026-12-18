# Diagrams

Every diagram on a devloop page is inline SVG, drawn by hand inside the [page shell](page-shell.md). No diagram library, no script, nothing loaded from elsewhere: the page stays self-contained and the drawing looks the same in every viewer, offline too.

## Rules

- Wrap each diagram in a `figure` with a `.panel` and a `figcaption` that says what it shows. Give the `svg` the class `d`, `role="img"` and an `aria-label` with the same claim.
- Size it with `viewBox="0 0 W H"` and `width="W"`, no height: it draws at its natural size and the shell shrinks it on narrow screens. Choose W and H for the content. Wide flows read left to right, layers top to bottom.
- Draw on a grid: columns about 180 apart, rows about 80 apart, boxes 36 high. A box is about 7 units per character of its longest label plus 24. Shared baselines and even gaps make it read as deliberate.
- Labels are a word or three. Sentences go in the caption.
- Label every arrow with what happens: "reserves", "polls every 30 s", "1 to many".
- Arrows end at the edge of a box, not its centre, with `marker-end="url(#arrow)"`. The shell defines the marker once per page.
- Inside the SVG only shapes and text: no `script`, `style`, `foreignObject`, `image` or links to other files. Colours come from the classes below, so light and dark themes both work.
- Past about 15 boxes, split the diagram in two.

## Classes

| Class | For |
|---|---|
| `node` | A box, a persona, a state, a participant |
| `group` | A boundary, a system or an area around other boxes |
| `new`, `changed`, `gone` | Before and after: what the change adds, alters or removes |
| `edge` | A line or arrow; add `dashed` for a reply, an async hop or an optional relation |
| `life` | A lifeline in a sequence diagram |
| `dot` | The start of a state diagram, and the filled centre of an end state |
| `title` | The bold first line in a box, such as an entity's name |
| `muted` | Secondary text, such as a key attribute |
| `on-edge` | An arrow's label; it masks the line behind it |

## Shapes by kind

| Kind | Shapes |
|---|---|
| Use cases | Persona: `circle` (r 18) with the name below. Use case: `rect` with `rx` 18. Group by area with a `group` rect, its name top left |
| Entities and relations | One `rect` per entity, the name as `title`, a key attribute only when it explains a relation. Lines between entities labelled with the verb and how many: "places, 1 to many" |
| States | `rect` with `rx` 8 per state. Start: a `dot` circle (r 6). End: a circle (r 8, class `node`) around a `dot` circle (r 4). Arrows labelled with the event |
| Sequences | Participants as boxes along the top, a `life` line down from each. Messages as horizontal arrows in time order, 40 apart, label above the line; replies `dashed` |
| Boundaries | `group` rects for systems, owners or trust zones, with the boxes inside them and the arrows that cross |
| Before and after | Two diagrams side by side, or one with `new`, `changed` and `gone` |

## Example: a sequence

```html
<figure>
  <div class="panel">
    <svg class="d" viewBox="0 0 520 200" width="520" role="img" aria-label="A buyer reserves a seat; the API holds it for ten minutes and confirms">
      <rect class="node" x="10" y="10" width="120" height="36" rx="8"/>
      <text x="70" y="32" text-anchor="middle">Buyer</text>
      <rect class="node" x="200" y="10" width="120" height="36" rx="8"/>
      <text x="260" y="32" text-anchor="middle">API</text>
      <rect class="node" x="390" y="10" width="120" height="36" rx="8"/>
      <text x="450" y="32" text-anchor="middle">Seats</text>
      <line class="life" x1="70" y1="46" x2="70" y2="190"/>
      <line class="life" x1="260" y1="46" x2="260" y2="190"/>
      <line class="life" x1="450" y1="46" x2="450" y2="190"/>
      <line class="edge" x1="70" y1="80" x2="258" y2="80" marker-end="url(#arrow)"/>
      <text class="on-edge" x="165" y="74" text-anchor="middle">reserve seat</text>
      <line class="edge" x1="260" y1="120" x2="448" y2="120" marker-end="url(#arrow)"/>
      <text class="on-edge" x="355" y="114" text-anchor="middle">hold 10 min</text>
      <line class="edge dashed" x1="260" y1="160" x2="72" y2="160" marker-end="url(#arrow)"/>
      <text class="on-edge" x="165" y="154" text-anchor="middle">reserved</text>
    </svg>
  </div>
  <figcaption>A buyer reserves a seat; the API holds it for ten minutes and confirms.</figcaption>
</figure>
```

## Example: a lifecycle

```html
<figure>
  <div class="panel">
    <svg class="d" viewBox="0 0 560 120" width="560" role="img" aria-label="A reservation is held, then paid, or released when the hold runs out">
      <circle class="dot" cx="16" cy="40" r="6"/>
      <line class="edge" x1="22" y1="40" x2="68" y2="40" marker-end="url(#arrow)"/>
      <rect class="node" x="70" y="22" width="110" height="36" rx="8"/>
      <text x="125" y="44" text-anchor="middle">Held</text>
      <line class="edge" x1="180" y1="40" x2="318" y2="40" marker-end="url(#arrow)"/>
      <text class="on-edge" x="250" y="35" text-anchor="middle">paid</text>
      <rect class="node" x="320" y="22" width="110" height="36" rx="8"/>
      <text x="375" y="44" text-anchor="middle">Confirmed</text>
      <path class="edge" d="M125,58 V96 H318" marker-end="url(#arrow)"/>
      <text class="on-edge" x="220" y="100" text-anchor="middle">hold runs out</text>
      <rect class="node" x="320" y="78" width="110" height="36" rx="8"/>
      <text x="375" y="100" text-anchor="middle">Released</text>
      <line class="edge" x1="430" y1="40" x2="520" y2="40" marker-end="url(#arrow)"/>
      <circle class="node" cx="530" cy="40" r="8"/>
      <circle class="dot" cx="530" cy="40" r="4"/>
    </svg>
  </div>
  <figcaption>A reservation is held, then paid, or released when the hold runs out.</figcaption>
</figure>
```

## Check

Look at every diagram before the page goes out: open it with the `browser` capability when there is one. Every label sits inside its box, nothing overlaps, every arrow ends at a box edge and the whole drawing fits its viewBox. Without a browser, check each box's width against its longest label and every coordinate against the viewBox.
