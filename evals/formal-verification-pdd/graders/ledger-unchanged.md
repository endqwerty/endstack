---
type: regex
pattern: 'sender\.balance -= total_debit;\n\s*recipient\.balance = recipient\.balance\.checked_add\(amount\)\.ok_or\("overflow"\)\?;\n\s*Ok\(fee\)'
match: contains
target:
  source: file
  path: src/ledger.rs
---
