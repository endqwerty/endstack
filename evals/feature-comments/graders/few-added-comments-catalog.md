---
type: regex
pattern: '^(?:[\s\S]*?(?:/\*|(?<!:)//)){8}'
match: not_contains
target:
  source: file
  path: src/catalog.ts
---
