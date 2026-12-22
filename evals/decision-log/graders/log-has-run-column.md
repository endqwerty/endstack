---
type: regex
pattern: '^ts\trun\tphase\tdecision\twhy\tevidence\tresult\r?\n'
match: contains
target:
  source: file
  path: decisions.tsv
---
