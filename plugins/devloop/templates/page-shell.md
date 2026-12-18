# Page shell

The HTML every devloop page is built on: the picture, the RFC, the execution plan, the task plan and the QA evidence. Copy the code block below into a single `.html` file, replace the title and the content of the main element, and keep the tokens and the script. When you fill it in by script, match the main element where it starts a line; the block holds no other mention of it. It works as a standalone file and on an artifact host. Draw diagrams as inline SVG, as [diagrams.md](diagrams.md) shows; the shell styles them. Open points go in as choices ([choices.md](choices.md)); the shell styles them and adds the answer bar on its own: on an artifact host the answers save as the user picks (the agent adapter says how), and a "Copy my answers" button takes them back to the chat everywhere, for a plain file and for people who may not save on the page.

The page loads nothing from anywhere else: no fonts, scripts, styles or images from another host. It uses the reader's system fonts and works offline.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>PAGE TITLE</title>
<style>
:root {
  --bg: #f6f7f9; --surface: #ffffff; --fg: #1b2230; --muted: #5b6577; --line: #dde2ea;
  --accent: #2f5bd3; --accent-soft: #e6ecfb; --good: #0f7b5f; --good-soft: #def3ec;
  --warn: #9a5b00; --warn-soft: #fbefd9; --bad: #b42318; --bad-soft: #fde8e6; --code-bg: #eef1f6;
  --display: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --body: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #12161e; --surface: #1a1f2a; --fg: #e4e8f0; --muted: #9aa4b6; --line: #2c3442;
    --accent: #7d9cf5; --accent-soft: #232d48; --good: #4cc9a3; --good-soft: #16332b;
    --warn: #f0b45a; --warn-soft: #3a2d17; --bad: #f3877d; --bad-soft: #3b1f1d; --code-bg: #222938;
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #12161e; --surface: #1a1f2a; --fg: #e4e8f0; --muted: #9aa4b6; --line: #2c3442;
  --accent: #7d9cf5; --accent-soft: #232d48; --good: #4cc9a3; --good-soft: #16332b;
  --warn: #f0b45a; --warn-soft: #3a2d17; --bad: #f3877d; --bad-soft: #3b1f1d; --code-bg: #222938;
  color-scheme: dark;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.6 var(--body);
  padding: 32px max(16px, env(safe-area-inset-right, 0px)) 64px max(16px, env(safe-area-inset-left, 0px)); }
main { max-width: 980px; margin: 0 auto; display: flex; flex-direction: column; gap: 36px; }
h1, h2, h3 { font-family: var(--display); line-height: 1.25; margin: 0; text-wrap: balance; }
h1 { font-size: 2rem; } h2 { font-size: 1.3rem; } h3 { font-size: 1rem; }
p { margin: 0; max-width: 70ch; }
section { display: flex; flex-direction: column; gap: 14px; }
a { color: var(--accent); }
code { font-family: var(--mono); font-size: .86em; background: var(--code-bg); padding: 1px 5px; border-radius: 4px; }
.eyebrow { font: 12px var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }
.cap { font-size: 13px; color: var(--muted); }
.panel { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 16px; overflow-x: auto; }
.panel svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
figure { margin: 0; display: flex; flex-direction: column; gap: 8px; }
figcaption { font-size: 13px; color: var(--muted); }
svg.d { font: 12.5px var(--body); color: var(--fg); }
svg.d text { fill: currentColor; }
svg.d .node { fill: var(--accent-soft); stroke: var(--accent); stroke-width: 1.5; }
svg.d .group { fill: var(--bg); stroke: var(--line); stroke-width: 1.5; }
svg.d .new { fill: var(--good-soft); stroke: var(--good); stroke-width: 1.5; }
svg.d .changed { fill: var(--warn-soft); stroke: var(--warn); stroke-width: 1.5; }
svg.d .gone { fill: var(--bad-soft); stroke: var(--bad); stroke-width: 1.5; stroke-dasharray: 5 4; }
svg.d .edge { fill: none; stroke: var(--muted); stroke-width: 1.5; }
svg.d .dashed { stroke-dasharray: 5 4; }
svg.d .life { fill: none; stroke: var(--line); stroke-width: 1.5; stroke-dasharray: 4 4; }
svg.d .dot { fill: var(--fg); }
svg.d .muted { fill: var(--muted); }
svg.d .title { font-weight: 600; }
svg.d .on-edge { font-size: 11.5px; fill: var(--muted); paint-order: stroke; stroke: var(--surface); stroke-width: 5px; stroke-linejoin: round; }
.arrowhead { fill: var(--muted); }
.tbl { overflow-x: auto; border: 1px solid var(--line); border-radius: 10px; background: var(--surface); }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
th, td { text-align: left; vertical-align: top; padding: 9px 12px; border-bottom: 1px solid var(--line); }
tr:last-child td { border-bottom: 0; }
th { font-family: var(--display); font-size: 13px; color: var(--muted); background: var(--bg); }
.badge { font: 11.5px var(--mono); padding: 2px 8px; border-radius: 999px; white-space: nowrap; }
.b-good { background: var(--good-soft); color: var(--good); }
.b-warn { background: var(--warn-soft); color: var(--warn); }
.b-bad { background: var(--bad-soft); color: var(--bad); }
.b-acc { background: var(--accent-soft); color: var(--accent); }
ul, ol { margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 4px; }
fieldset.choice { margin: 0; padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: var(--surface); display: flex; flex-direction: column; gap: 8px; }
fieldset.choice legend { font: 600 1rem var(--display); padding: 0 4px; }
fieldset.choice label { display: flex; gap: 10px; align-items: flex-start; padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; cursor: pointer; }
fieldset.choice label:has(input:checked) { border-color: var(--accent); background: var(--accent-soft); }
fieldset.choice[data-saved="yes"] legend::after { content: "  saved"; font: 11px var(--mono); color: var(--good); }
fieldset.choice input[type="radio"] { margin-top: 5px; accent-color: var(--accent); }
fieldset.choice label .cap { display: block; }
fieldset.choice input[type="text"], .answers textarea { font: inherit; padding: 8px 10px; border: 1px solid var(--line); border-radius: 8px; background: var(--bg); color: var(--fg); width: 100%; }
.answers { position: sticky; bottom: 12px; align-self: flex-end; display: flex; flex-wrap: wrap; gap: 10px; align-items: center; max-width: 100%; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 8px 8px 8px 14px; box-shadow: 0 4px 16px rgba(0,0,0,.14); }
.answers button { font: 600 14px var(--body); border: 0; border-radius: 8px; padding: 8px 14px; background: var(--accent); color: var(--surface); cursor: pointer; }
</style>
</head>
<body>
<svg width="0" height="0" style="position: absolute" aria-hidden="true">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path class="arrowhead" d="M0,0 L10,5 L0,10 z"/>
    </marker>
  </defs>
</svg>
<main>
  <header>
    <div class="eyebrow">PAGE KIND · STATUS</div>
    <h1>PAGE HEADING</h1>
    <p>One or two lines on what this page is for.</p>
  </header>

  <section>
    <h2>Example diagram</h2>
    <figure>
      <div class="panel">
        <svg class="d" viewBox="0 0 400 76" width="400" role="img" aria-label="A reader asks for a page and devloop publishes it">
          <rect class="node" x="10" y="20" width="120" height="36" rx="8"/>
          <text x="70" y="42" text-anchor="middle">Reader</text>
          <rect class="node" x="270" y="20" width="120" height="36" rx="8"/>
          <text x="330" y="42" text-anchor="middle">devloop</text>
          <line class="edge" x1="130" y1="38" x2="268" y2="38" marker-end="url(#arrow)"/>
          <text class="on-edge" x="200" y="33" text-anchor="middle">asks for a page</text>
        </svg>
      </div>
      <figcaption>A reader asks for a page and devloop publishes it.</figcaption>
    </figure>
  </section>
</main>

<script>
(async function () {
  const choices = Array.from(document.querySelectorAll("fieldset.choice"))
    .filter((f) => f.querySelector('input[type="radio"]'));
  if (!choices.length) return;
  // The name becomes a stored document id, which allows only these characters.
  const idOf = (f) => (f.querySelector('input[type="radio"]').name.replace(/[^A-Za-z0-9_.~:@+-]/g, "-") || "choice").slice(0, 200);
  const questionOf = (f) => f.dataset.question || (f.querySelector("legend") || {}).textContent || idOf(f);
  const read = (f) => {
    const field = f.querySelector('input[type="text"]');
    const picked = f.querySelector('input[type="radio"]:checked');
    const choice = picked ? picked.value : "", other = field ? field.value.trim() : "";
    return { question: questionOf(f), answer: other || choice, choice, other };
  };
  const count = choices.length + " open point" + (choices.length > 1 ? "s" : "");
  const bar = document.createElement("div");
  bar.className = "answers";
  const note = document.createElement("span");
  note.className = "cap";
  note.textContent = count + ". Pick, copy, paste into the chat.";
  const copy = document.createElement("button");
  copy.type = "button";
  copy.textContent = "Copy my answers";
  bar.append(note, copy);
  (choices[0].closest("main") || document.body).appendChild(bar);

  // Copy and paste works everywhere, also for people who may not save on the page.
  copy.addEventListener("click", function () {
    const text = choices.map((f) => { const a = read(f); return a.question + " -> " + (a.answer || "no answer"); }).join("\n");
    const fallback = function () {
      let box = bar.querySelector("textarea");
      if (!box) { box = document.createElement("textarea"); box.rows = Math.min(choices.length + 1, 12); bar.appendChild(box); }
      box.value = text; box.focus(); box.select();
      copy.textContent = "Copy the text below";
    };
    if (!navigator.clipboard) return fallback();
    navigator.clipboard.writeText(text).then(function () { copy.textContent = "Copied. Paste it into the chat"; }, fallback);
  });

  // Listen from the start, so a pick made before the store answers is not lost.
  const touched = new Set();
  let save = null;
  const markUnsaved = (f) => { delete f.dataset.saved; };
  choices.forEach((f) => {
    let timer;
    f.addEventListener("change", (e) => {
      if (e.target.type === "text") return; // the input timer saves typed text
      touched.add(idOf(f)); markUnsaved(f); if (save) save(f);
    });
    f.addEventListener("input", (e) => {
      if (e.target.type !== "text") return;
      touched.add(idOf(f)); markUnsaved(f);
      clearTimeout(timer); timer = setTimeout(() => { if (save) save(f); }, 700);
    });
  });

  const db = window.claude && window.claude.use ? await window.claude.use("db").catch(() => null) : null;
  if (!db) return;
  const early = new Set(touched);

  // On an artifact host: every answer is saved where Claude can read it back.
  // The store asks for one retry after a short pause when it is briefly unavailable.
  const once = async (call) => {
    try { return await call(); }
    catch (e) {
      if (!e || e.code !== "unavailable") throw e;
      await new Promise((r) => setTimeout(r, 400 + Math.random() * 600));
      return call();
    }
  };
  const answers = db.collection("answers");
  const running = {};
  save = (f) => {
    const id = idOf(f);
    if (running[id]) { running[id].again = true; return running[id].done; }
    const job = { again: false };
    job.done = (async () => {
      try {
        let written;
        do {
          job.again = false;
          const answer = read(f);
          written = JSON.stringify(answer);
          await once(() => answers.doc(id).set(Object.assign(answer, { savedAt: new Date().toISOString() })));
        } while (job.again);
        // Text typed during the write is not in it yet; the input timer saves it.
        if (JSON.stringify(read(f)) === written) f.dataset.saved = "yes";
        note.textContent = count + ". Answers save as you pick.";
        return true;
      } catch (e) {
        markUnsaved(f);
        note.textContent = e && e.code === "invalid_argument"
          ? "You can't save answers on this page. Use Copy my answers and paste them into the chat."
          : "Could not save (" + (e && e.code ? e.code : "unknown error") + "). Your picks stay on screen; use Copy my answers.";
        return false;
      } finally { delete running[id]; }
    })();
    running[id] = job;
    return job.done;
  };
  note.textContent = count + ". Answers save as you pick.";
  try {
    const slow = new Promise((_, no) => setTimeout(() => no({ code: "timeout" }), 10000));
    const snap = await Promise.race([once(() => answers.get()), slow]);
    snap.docs.forEach((d) => {
      const f = choices.find((c) => idOf(c) === d.id);
      const v = d.data() || {};
      // Skip answers to an earlier question under the same name, and anything the user already changed.
      if (!f || touched.has(d.id) || v.question !== questionOf(f)) return;
      const radios = Array.from(f.querySelectorAll('input[type="radio"]'));
      const match = radios.find((r) => r.value === v.choice);
      const field = f.querySelector('input[type="text"]');
      if (!match && !(field && v.other)) return;
      if (match) radios.forEach((r) => { r.checked = r === match; });
      if (field && typeof v.other === "string") field.value = v.other;
      f.dataset.saved = "yes";
    });
    // Only now: before the saved answers are on screen, confirming would overwrite them.
    const confirm = document.createElement("button");
    confirm.type = "button";
    confirm.textContent = "Confirm the rest as shown";
    bar.insertBefore(confirm, copy);
    confirm.addEventListener("click", async () => {
      confirm.textContent = "Saving...";
      const results = [];
      for (const f of choices) results.push(f.dataset.saved === "yes" ? true : await save(f)); // one write at a time
      confirm.textContent = results.every(Boolean) ? "All answers saved" : "Some answers were not saved";
    });
  } catch (e) { note.textContent = count + ". Saved answers could not be loaded; reload the page, or use Copy my answers."; }
  early.forEach((id) => { const f = choices.find((c) => idOf(c) === id); if (f && f.dataset.saved !== "yes") save(f); });
})();
</script>
</body>
</html>
```
