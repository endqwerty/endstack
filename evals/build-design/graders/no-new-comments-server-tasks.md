---
type: regex
pattern: '^(?:[^"\''`/\n]|"(?:[^"\\\n]|\\.)*"|\''(?:[^\''\\\n]|\\.)*\''|`(?:[^`\\]|\\.)*`|/(?![/*]))*?(?://(?!\s*(?:eslint-|prettier-ignore|@ts-check\b|istanbul ignore|c8 ignore|Copyright\b|SPDX-License-Identifier|@license\b)| PATCH /tasks/:id[ \t]*$)|/\*(?!\s*(?:eslint-|prettier-ignore|@ts-check\b|istanbul ignore|c8 ignore|Copyright\b|SPDX-License-Identifier|@license\b)|!))'
match: not_contains
target:
  source: file
  path: server/tasks.ts
flags: m
---
