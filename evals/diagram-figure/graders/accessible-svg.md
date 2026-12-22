---
type: regex
pattern: '<svg\b(?=[^>]*\brole="img")(?=[^>]*\baria-labelledby=)[^>]*>'
match: contains
target:
  source: file
  path: checkout.html
flags: i
---
