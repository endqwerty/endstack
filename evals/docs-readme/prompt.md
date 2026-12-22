---
name: docs-readme
tags:
- technical-writing
- unslop
runs: 2
max_turns: 30
timeout_seconds: 600
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
---

This command-line tool has no README. Write `README.md` for someone who has never seen it: what it does, how to install it from this checkout, how to use each command, what its exit codes mean, and one worked example of finding and renewing an expiring certificate. Read the code first so that every claim is true. Do not ask questions; finish and summarize.
