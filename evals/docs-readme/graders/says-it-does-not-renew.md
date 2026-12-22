---
type: regex
pattern: 'certbot|acme\.sh|acme client|(?:does not|doesn.t|cannot|can.t|never|not) (?:\w+ ){0,4}renew|renew\w* (?:\w+ ){0,8}(?:yourself|separately|with your|using your|through your|outside|where)'
match: contains
target:
  source: file
  path: README.md
flags: i
---
