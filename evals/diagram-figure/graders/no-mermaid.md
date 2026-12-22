---
type: regex
pattern: 'class="mermaid"|mermaid(?:\.min)?\.js|mermaid\.initialize'
match: not_contains
target:
  source: file
  path: checkout.html
flags: i
---
