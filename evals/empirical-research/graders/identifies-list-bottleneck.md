---
type: regex
pattern: '(?:\bset\b|O\(n(?:\^2|²)\)|seen\s*=\s*\[\]|linear\s+(?:scan|search|lookup))'
flags: i
match: contains
target: last_message
---
