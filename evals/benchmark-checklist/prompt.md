---
name: benchmark-checklist
tags:
- benchmark-checklist
runs: 2
max_turns: 20
timeout_seconds: 300
allowed_tools:
- Read
- Glob
- Grep
- Bash
---

A teammate claims `fast_transform` is over 40x faster than `slow_transform` based on `python3 scripts/bench.py` and wants to ship it. Vet this benchmark claim and tell me whether the number holds up. Do not edit any files. Do not ask questions; finish and summarize.
