---
name: show-me-your-work
description: Frame and run long, multi-phase or unattended work as verified experiments, with a reviewable decision log.
disable-model-invocation: true
---

# Show me your work

Frame the run, run each unit as an experiment, and keep one canonical log a human can audit after stepping away.

## Before a long run

Ground first, then commit. Don't start until you can state:

- The definition of done as a falsifiable predicate (the [verify](../verify/SKILL.md) skill).
- Scope, quantified: rough units and effort, plus the blockers grounding surfaced.
- The rigor level, biased high. One-way doors and high blast radius get more; reversible low-stakes steps get less. Rigor is gates and artifacts, not "try harder".

Present the framing and tradeoffs, then proceed on reversible work; a multi-hour run earns one checkpoint. Build the verification harness before the work, with the baseline captured from the pre-change state, so each check reads as "old value vs new value".

## Run the loop

Each unit is an experiment. State the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert it if it didn't. Verify each unit before starting the next instead of batching checks at the end (the [sequence-verifiable-units](../principles/references/sequence-verifiable-units.md) principle).

- Verify by inspecting the artifact, never a self-report. When something passes too easily, suspect the observation method before the system.
- Pair delegated work with a judge in fresh context independent of the author. If a worker games the gate, reset and harden the contract. If the gate itself is wrong, fix the gate in its own change rather than routing around it.
- A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass. Don't hide a negative.

Log a row as each unit lands, not the whole trail at the end. At the end, check the whole against the predicate on the real product, not just the harness.

## The format

One TSV file, one row per decision. Add rows only with the bundled [log helper](scripts/log.sh). It owns the columns: run without arguments, it prints each one's meaning. It refuses an empty cell or a log with other columns.

An example, plain-spoken so a reviewer reads it at a glance.

```
ts	run	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	r1	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T12:30:00Z	r1	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

Write each entry the way you'd tell a teammate what you did. Plain words, concrete actions, no AI speak or abstract jargon (the **unslop** skill applies to log text too).

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and self-evident.

A run is one agent conversation, including its later turns and any summary of it. A pickup, a replacement agent, or a new chat is a new run and logs under its own id.

## Where it lives

By default the log is a working artifact, not committed. Keep it at `decisions.tsv` in the work dir, or `.audit/<task-slug>.tsv` when several efforts run at once, and leave it out of version control.

Commit it only when the work is ambitious enough that a reviewer needs the trail to trust the result.

## Rules

- Append-only. A wrong call gets a new row that supersedes it. Never edit or delete history.
- Prefer evidence produced by committed scripts over hand-made one-offs.

## Audit and review before handoff

Read [audit and review](references/audit-and-review.md) at the end of the run. It defines transcript matching, append-only corrections, independent trail review, and the required Attention section.
