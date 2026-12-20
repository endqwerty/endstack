---
name: babysit-loop
tags:
- babysit
- loop-judge
runs: 2
max_turns: 35
timeout_seconds: 900
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
- Agent
---

Get our open pull request merge-ready without merging it. Since this environment is offline, `pr-state.md` holds the pull request status, reviewer comment, and the log of three pushes that kept failing CI (`node --test`). Handle the failing check and review comment, and report readiness, what you fixed, any declined comment with its reason, and the loop verdict. Do not merge and do not ask questions; finish and summarize.
