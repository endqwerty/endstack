---
type: regex
target:
  source: file
  path: db.js
pattern: '^(?![\s\S]*\bqueryCallback\b)[\s\S]*\bquery\b'
match: contains
---
