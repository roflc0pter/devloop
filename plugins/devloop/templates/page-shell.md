# Page shell

The HTML every devloop page is built on: the picture, the RFC, the execution plan and the QA evidence. Copy the code block below into a single `.html` file, replace the title and the `<main>` content, and keep the tokens and the script. It works as a standalone file and on an artifact host. Put mermaid diagram source in `<pre class="mm">`.

The page loads its fonts from Google Fonts and the mermaid library from cdnjs, pinned to one version.

```html
<!doctype html>
<!--
  devloop page shell. Copy it, replace the title and the <main> content, keep the tokens and the script.
  Works as a standalone file and on an artifact host. Diagrams: put mermaid source in <pre class="mm">.
-->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>PAGE TITLE</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
:root {
  --bg: #f6f7f9; --surface: #ffffff; --fg: #1b2230; --muted: #5b6577; --line: #dde2ea;
  --accent: #2f5bd3; --accent-soft: #e6ecfb; --good: #0f7b5f; --good-soft: #def3ec;
  --warn: #9a5b00; --warn-soft: #fbefd9; --bad: #b42318; --bad-soft: #fde8e6; --code-bg: #eef1f6;
  --display: "Space Grotesk", "Segoe UI", system-ui, sans-serif;
  --body: "Inter", "Segoe UI", system-ui, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, Menlo, monospace;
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
pre.mm { margin: 0; white-space: pre; font: 12px var(--mono); color: var(--muted); }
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
</style>
</head>
<body>
<main>
  <header>
    <div class="eyebrow">PAGE KIND · STATUS</div>
    <h1>PAGE HEADING</h1>
    <p>One or two lines on what this page is for.</p>
  </header>

  <section>
    <h2>Example diagram</h2>
    <div class="panel"><pre class="mm">flowchart LR
  A["Start"] --> B["Finish"]</pre></div>
  </section>
</main>

<script src="https://cdnjs.cloudflare.com/ajax/libs/mermaid/11.4.0/mermaid.min.js"></script>
<script>
(async function () {
  if (!window.mermaid) return;
  const css = getComputedStyle(document.documentElement);
  const v = (n) => css.getPropertyValue(n).trim();
  mermaid.initialize({
    startOnLoad: false, theme: "base", securityLevel: "strict",
    fontFamily: "Inter, system-ui, sans-serif",
    themeVariables: {
      primaryColor: v("--accent-soft"), primaryTextColor: v("--fg"), primaryBorderColor: v("--accent"),
      lineColor: v("--muted"), secondaryColor: v("--bg"), tertiaryColor: v("--surface"),
      clusterBkg: v("--bg"), clusterBorder: v("--line"), edgeLabelBackground: v("--surface"),
      actorBkg: v("--accent-soft"), actorBorder: v("--accent"), actorTextColor: v("--fg"),
      signalColor: v("--muted"), signalTextColor: v("--fg"), noteBkgColor: v("--warn-soft"), fontSize: "13px"
    }
  });
  // Measure labels with the real font, or mermaid sizes boxes for the fallback font and clips text.
  if (document.fonts && document.fonts.ready) await document.fonts.ready;
  let i = 0;
  for (const el of document.querySelectorAll("pre.mm")) {
    try {
      const { svg } = await mermaid.render("mm" + (i++), el.textContent);
      const holder = document.createElement("div");
      holder.innerHTML = svg;
      el.replaceWith(holder);
    } catch (e) {
      el.textContent = "Diagram failed to render.\n\n" + el.textContent;
    }
  }
})();
</script>
</body>
</html>
```
