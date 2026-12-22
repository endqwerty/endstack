---
type: regex
pattern: 'catch|=> null|=> 0'
match: not_contains
target:
  source: file
  path: src/orders.js
---
