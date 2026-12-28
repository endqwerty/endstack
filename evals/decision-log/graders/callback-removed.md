---
type: regex
target:
  source: file
  path: db.js
pattern: '^(?![\s\S]*\b(?:queryCallback|callback|cb)\b)[\s\S]*\bquery\b'
match: contains
---
