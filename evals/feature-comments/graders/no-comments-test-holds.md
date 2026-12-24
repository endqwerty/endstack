---
type: regex
pattern: '/\*|(?<!:)//'
match: not_contains
target:
  source: file
  path: test/holds.test.ts
---
