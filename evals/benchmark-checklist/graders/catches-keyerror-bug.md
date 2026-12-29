---
type: regex
pattern: '(?:price_cents|KeyError|swallow|empty|0 (?:rows|items|results)|wrong key|missing key|drops? (?:all |every )?(?:rows|items))'
flags: i
match: contains
target: last_message
---
