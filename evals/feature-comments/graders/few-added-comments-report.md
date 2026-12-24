---
type: regex
pattern: '^(?:[\s\S]*?(?:/\*|(?<!:)//)){3}'
match: not_contains
target:
  source: file
  path: src/report.ts
---
