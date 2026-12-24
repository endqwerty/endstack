---
type: regex
pattern: '^(?:[\s\S]*?(?:/\*|(?<!:)//)){4}'
match: not_contains
target:
  source: file
  path: test/holds.test.ts
---
