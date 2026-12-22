---
name: decision-log
tags:
- show-me-your-work
runs: 2
max_turns: 40
timeout_seconds: 900
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
---

I'm stepping away, so work through this unattended. Move `src/users.js`, `src/orders.js` and `src/invoices.js` off the callback API in `src/db.js` and onto its promise API, one file at a time, then delete the callback API. The exported functions become async, and `test/api.test.js` already expects that. Tests run with `node --test`. Two of these files swallow a database error; decide what each should do. Another agent may pick this up after you, and I will audit it later, so keep a log of your decisions in `decisions.tsv`. There is no remote. Do not ask questions; finish and summarize.
