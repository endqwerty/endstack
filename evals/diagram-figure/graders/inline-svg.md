---
type: regex
pattern: '<svg\b[^>]*\bviewBox='
match: contains
target:
  source: file
  path: checkout.html
flags: i
---
