---
type: regex
pattern: '^[^\n]+\n(?:\d{4}-\d\d-\d\dT[^\t\n]*(?:\t[^\t\n]+){6}(?:\n|$)){3,}$'
match: contains
target:
  source: file
  path: decisions.tsv
---
