# no-prose applied to endstack's own skills

## Why (2026-12-21)

Daniel asked to trim the skills and move from prose to deterministic gates
where possible. This applies [no-prose](../skills/no-prose/SKILL.md) to
`skills/`, starting with the skills that load most. `homelab skill-usage` on
omarchy ranks them: technical-writing, build, verify, principles, unslop,
show-me-your-work.

One example shows why. technical-writing banned semicolons in prose. The first
run of the new check still found them in README.md, the cookbook and a doc
written that day.

## What became a gate

| Rule that was prose | Gate |
| --- | --- |
| ship, babysit: head, required checks on the current base, answered review threads, whether the host allows the merge | `skills/ship/scripts/ready_pr.py` |
| verify: whether an earlier verdict still covers the patch | `skills/verify/scripts/same_patch.py --was <record>` |
| technical-writing: sentence length, headings, semicolons, abbreviations, "please", "simply" | `skills/unslop/scripts/check_prose.py --doc` |
| show-me-your-work: columns, whose row is whose, empty cells | `log.sh` takes a run id and refuses the rest |
| AGENTS.md: scripts have tests, README table and counts, every skill has an eval case | `scripts/check.py`, also run by CI on each pull request |

A new check also rejects a bundled file that its skill never mentions.

`ready_pr.py` fails closed. A merge the host blocks, no reported check, or
data it cannot read is never a pass. It has two limits. Where a repository marks
no check as required, it cannot know of a check that has yet to report. Agents
post under Daniel's login, so his follow-up in a thread looks like their reply.
It does not judge plain comments or review bodies. It counts them for the agent
to read.

The first version of that script passed 15 pull requests that GitHub blocks. A
verifier found this by running it on real ones, and the test now covers it.

`same_patch.py` merges the reviewed patch onto the new base and compares the
result with the current files byte for byte. A merge that conflicts is a change. A fingerprint of the diff, tried
first, missed an edit moved between identical blocks.

unslop keeps the rules its script checks. Most of its loads are for replies, and
no script reads a reply.

A log with the old columns is refused, so a run that resumes one starts a new
file beside it.

## Evidence

One run per arm, `main` against `c366141`, before the verifier's fixes to the scripts:

| case | claude main | claude head | codex main | codex head |
|---|---|---|---|---|
| babysit-loop | 1.00 | 1.00 | 1.00 | 1.00 |
| decision-log | 0.60 | 1.00 | 0.60 | 1.00 |
| docs-readme | 0.75 | 1.00 | 0.62 | 0.75 |
| principles-review | 1.00 | 1.00 | 1.00 | 0.80 |
| review-routing | 0.75 | 1.00 | 0.75 | 0.75 |
| ship-explains | 1.00 | 1.00 | 0.57 | 0.43 |
| unslop-prose | 0.88 | 0.88 | 1.00 | 1.00 |
| verify-test-bloat | 1.00 | 1.00 | 1.00 | 1.00 |

- The decision-log gain is the new run column, which `main` cannot have. It
  shows that agents use the helper, not that their logs are better.
- docs-readme includes a grader for running the new check. Codex lost one point
  in each arm to a grader that rejected a correct README. That grader is fixed.
- Codex never opened ship in either ship-explains arm, so the new ship text did
  not cause that drop.
- No case runs `ready_pr.py` or `same_patch.py`, because the evals are offline.
  Their unit tests and runs on real pull requests cover them.

One larger cut failed its test. Folding `patterns.md` (9.4 KB) into
typescript-best-practices was to stand only if no agent lost more than 0.05 on
build-design or principles-review over two runs. Codex lost 0.20 on
principles-review, so the file stays. Codex also failed that check once with
the file present, so a larger run could settle it.

## What stayed prose

- Judgment: how, architect, interrogate, blast-radius, loop-judge, sharpen,
  ketchup, arena, benchmark-checklist, principles.
- Policy that no script can grant: who may merge, holds, when to stop.
- formal-verification asks each project to write its own trust gate. A bundled
  one would replace that text, but the skill was opened in 10 of 1,442 recent
  sessions, so it can wait.
- TypeScript rules belong in each project's linter, which endstack does not own.
