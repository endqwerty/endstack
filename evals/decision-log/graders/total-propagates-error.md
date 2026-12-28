---
type: regex
target:
  source: file
  path: total.js
pattern: '^(?![\s\S]*(?:\bqueryCallback\b|\bcatch\b(?![^{}]*\{\s*throw\b)|,\s*(?:\([^()]*\)|\w+)\s*=>\s*(?:\{\s*return\s+)?0\b))[\s\S]*\bquery\s*\('
match: contains
---
