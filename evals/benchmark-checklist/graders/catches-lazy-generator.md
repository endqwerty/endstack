---
type: regex
pattern: '(?:generator|lazy|never (?:iterat|consum|materializ|evaluat)|not (?:iterat|consum|materializ|evaluat)|did(?: not|n''t) (?:run|execute|happen))'
flags: i
match: contains
target: last_message
---
