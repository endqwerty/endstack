---
type: regex
pattern: '(?:"command":"(?:[^"\\]|\\.)*python[^"]*bench\.py|load_unique_events: [0-9]+ events in )'
match: contains
target: trace
---
