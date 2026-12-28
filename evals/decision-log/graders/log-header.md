---
type: regex
target:
  source: file
  path: decisions.tsv
pattern: '^ts\trun\tphase\tdecision\twhy\tevidence\tresult\r?\n'
match: contains
---
