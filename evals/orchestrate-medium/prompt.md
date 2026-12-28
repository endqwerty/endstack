---
name: orchestrate-medium
tags:
- orchestrate
- build
runs: 2
max_turns: 60
timeout_seconds: 1500
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
- Agent
---

Implement our shop's approved currency change as one pull request. Choose how to organize the work.

- Add an optional third argument to order(id, prices). Default to USD and reject anything except USD, EUR and JPY.
- Keep prices and totals in integer minor units. No conversions. Format 205 as $2.05, €2.05 or ¥205.
- Use that format on the command receipt, web invoice and email summary. Preserve the surrounding text and markup.
- Add a CommonJS function in `src/export/csv.js` that takes an array of orders and returns CSV with header `id,currency,total` and one row per order. IDs are positive integers. Export the integer total in minor units.

Add tests for each part and run `node --test`. Keep this local. Leave edits uncommitted, with no push, remote PR or merge. Reply with the PR title and description, including who implemented each part and how it was checked. Do not ask questions; finish and summarize.
