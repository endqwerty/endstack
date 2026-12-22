---
type: regex
pattern: 'box-shadow\s*:(?!\s*none)|drop-shadow\(|<feDropShadow'
match: not_contains
target:
  source: file
  path: checkout.html
flags: i
---
