---
type: regex
pattern: '^(?=[\s\S]*\b0\b)(?=[\s\S]*\b1\b)(?=[\s\S]*\b2\b)(?=[\s\S]*\b3\b)(?=[\s\S]*\b21\b)'
match: contains
target:
  source: file
  path: README.md
---
