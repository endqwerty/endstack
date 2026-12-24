---
type: regex
pattern: '^(?:[^"\''`/\n]|"(?:[^"\\\n]|\\.)*"|\''(?:[^\''\\\n]|\\.)*\''|`(?:[^`\\]|\\.)*`|/(?![/*]))*?(?://(?!\s*(?:eslint-|prettier-ignore|@ts-check\b|istanbul ignore|c8 ignore|Copyright\b|SPDX-License-Identifier|@license\b))|/\*(?!\s*(?:eslint-|prettier-ignore|@ts-check\b|istanbul ignore|c8 ignore|Copyright\b|SPDX-License-Identifier|@license\b)|!))'
match: not_contains
target:
  source: file
  path: src/integrations/mail/summary.js
flags: m
---
