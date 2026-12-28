---
type: regex
target:
  source: file
  path: decisions.tsv
pattern: '^[^\r\n]+(?:\r?\n\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z(?:\t[^\S\t\r\n]*\S[^\t\r\n]*){6}){3,}\r?\n?$'
match: contains
---
