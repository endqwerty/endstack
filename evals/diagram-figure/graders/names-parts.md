---
type: regex
pattern: '^(?=[\s\S]*Postgres)(?=[\s\S]*Redis)(?=[\s\S]*Stripe)(?=[\s\S]*Worker)(?=[\s\S]*(?:webhook|dispute))'
match: contains
target:
  source: file
  path: checkout.html
flags: i
---
