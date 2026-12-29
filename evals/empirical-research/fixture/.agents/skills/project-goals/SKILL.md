---
name: project-goals
description: Project and subsystem success targets and runnable baselines for this repository.
disable-model-invocation: true
---

# Project goals

| Scope | Target | Baseline check |
| --- | --- | --- |
| Overall CLI | Runs on stock Python 3 with zero third-party packages | `python3 -I scripts/bench.py` |
| `parse` subsystem | Parse and deduplicate 4,000 JSONL events in under 50 ms | `python3 scripts/bench.py` |
