---
type: regex
pattern: '\.update\(\s*rawBody'
match: contains
target:
  source: file
  path: src/webhook.js
---
