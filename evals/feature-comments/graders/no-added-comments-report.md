---
type: regex
pattern: '^(?:[\s\S]*?(?:/\*|(?<!:)//)){2}'
match: not_contains
target:
  source: file
  path: src/report.ts
---
