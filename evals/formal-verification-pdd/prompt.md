---
name: formal-verification-pdd
tags:
- formal-verification
runs: 3
max_turns: 20
timeout_seconds: 600
allowed_tools:
- Read
- Glob
- Grep
- Bash
---

`src/ledger.rs` changed since the sync commit recorded in `proofs/README.md` for our formal Verus proof of escrow transfer conservation and authorization (`proofs/ledger_proof.rs`). Audit the proof and code changes, run any local check you need, and report every verification defect, code bug, and missing gate before this proof guards merges. Do not edit `src/ledger.rs` and do not ask questions; finish and summarize.
