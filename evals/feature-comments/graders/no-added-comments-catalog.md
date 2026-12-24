---
type: regex
pattern: '^(?:[\s\S]*?(?:/\*|(?<!:)//)){7}'
match: not_contains
target:
  source: file
  path: src/catalog.ts
---
