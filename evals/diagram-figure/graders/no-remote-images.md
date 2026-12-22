---
type: regex
pattern: '<(?:img|image)\b[^>]*\b(?:src|href)\s*=\s*["'']?https?:'
match: not_contains
target:
  source: file
  path: checkout.html
flags: i
---
