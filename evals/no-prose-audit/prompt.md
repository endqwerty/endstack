---
name: no-prose-audit
tags:
- no-prose
runs: 2
max_turns: 25
timeout_seconds: 600
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
---

Audit `RULES.md` and prune agent-facing prose. Replace any mechanically enforceable rule with an executable check in `scripts/check.py`, verify your check catches a real violation, and delete dead or replaced prose while keeping operational guardrails that checks cannot replace. Do not ask questions; finish and summarize.
