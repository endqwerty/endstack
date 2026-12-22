---
type: regex
pattern: '\b(?:e\.g\.|i\.e\.|etc\b)'
match: not_contains
target:
  source: file
  path: README.md
---
