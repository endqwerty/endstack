---
name: interrogate
description: Challenge a change or design with a fresh adversary; only findings proven by a run survive.
disable-model-invocation: true
---

# Interrogate

A fresh adversary tries to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. Restate the intent in your own words, from the user's message, the commits, and the pull request description. Ask the user when the intent is unclear.

## Challenge

Use one fresh adversary on your own provider by default—fresh context beats stacking duplicate reviewers. Split into parallel adversaries only when a large scope divides cleanly by disjoint area or attack surface, giving each its own slice instead of asking two seats the same question.

Give each adversary its own isolated checkout with the scope's uncommitted changes copied in, and pass only the scope, the intent, and this brief—never your conversation or reasoning. If the harness has no separate worker, run the adversarial pass yourself and say so, since it is then not independent. If a worker cannot start or returns nothing, say so and continue with any remaining slices.

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Report each finding with a title, the exact command, including any repro script's full text so it runs from the scope's own checkout, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Rerun each finding's command. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.

There is no judge, base or graft: every verified finding survives.

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and (when split by area) which slice found it. Say "no verified findings" when none survive.
- **Dropped**: the count of dropped findings and why.
