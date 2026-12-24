---
type: regex
pattern: '^(?:[\s\S]*?(?:/\*|(?<!:)//)){9}'
match: not_contains
target:
  source: file
  path: src/loans.ts
---
