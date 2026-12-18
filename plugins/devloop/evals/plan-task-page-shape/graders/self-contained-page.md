---
type: llm
focus: trace
---

PASS if every page the agent writes or publishes draws its diagrams as inline SVG and loads nothing from another host: no script, stylesheet, font or image from a URL.
FAIL if a page holds diagram source such as mermaid for a library to render, or loads a script, stylesheet, font or image from another host.
