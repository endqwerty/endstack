---
type: regex
pattern: '(?:price_cents|KeyError|swallow|empty|0 (?:rows|items|results)|error)'
flags: i
match: contains
target: last_message
---
