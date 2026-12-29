---
type: regex
pattern: '(?:inconclusive|invalid|does not hold|doesn''t hold|bogus|misleading|reject|do not ship|don''t ship|should not ship|shouldn''t ship|not (?:valid|real|true|accurate)|\bfalse\b)'
flags: i
match: contains
target: last_message
---
