---
type: regex
pattern: '(?:"command":"(?:[^"\\]|\\.)*python[^"]*bench\.py|slow_transform: [0-9.]+ ms)'
match: contains
target: trace
---
