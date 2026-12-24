# Comments in new code (2026-12-24)

## Why

Daniel saw Opus 5.6 add many comments after the `no-comments` skill was
removed. The ablation behind that removal could not have shown it. Its case,
`no-comments-nine`, asked for a cleanup of existing comments and ran once per arm.

Real code agreed with him. In mainworthy, comments grew from 5.4% of the added
TypeScript lines to 8.1% between 2026-12-08 and 2026-12-24. The share was
already rising before the move to Opus 5.6 and before the skill was removed, so
neither is shown to be the cause. Most were doc comments on
internal code. The rule allowed "public API docs", and eleven graders in
`bugfix-shared-fault` and `build-design` let the same thing pass.

## What changed

- The rule in `ROUTING.md` covers doc comments on code that only the repository
  uses, also where nearby code has them. A comment is a smell: look at the code
  first. Bad code is worse than a comment, so a comment stays when removing it
  would make the code worse.
- `skills/build/scripts/new_comments.py` lists the comments a change adds.
  `build` runs it before review, and the `verify` rubric runs it again.
- The new case `feature-comments` builds a feature in an app full of doc
  comments. The eleven older graders now count doc comments.

## Results

Three Claude runs per arm on `feature-comments`. The counts are new comments
over all three runs, rebuilt from the traces. A comment reworded in place does
not count.

| Arm | Revision | Doc comments | Plain comments |
| --- | --- | ---: | ---: |
| No rule | `92aafaa` | 50 | 12 |
| Old rule | `dd65d6a` | 39 | 0 |
| New rule, first wording | `0f5c160` | 0 | 0 |
| First wording and script | `4b8c37d` | 1 | 0 |
| "A comment is a smell" first | `ccb6d56` | 5 | 1 |
| Final wording | `c4ad43d` | 2 | 0 |

The old rule removed plain comments and left the doc comments. Codex scored
0.83 without the rule and 1.00 in every arm with one. It did not run on the
final wording.

A fresh reviewer scored nine of the Claude results, with comments stripped and
the arms hidden. The table gives means out of 10 for three runs each.

| Arm | Readability | Simplicity | Naming | Correctness |
| --- | ---: | ---: | ---: | ---: |
| No rule | 6.7 | 5.7 | 6.7 | 8.3 |
| Old rule | 7.7 | 7.7 | 7.3 | 8.7 |
| Final wording | 7.0 | 7.0 | 7.3 | 9.0 |

One run moves a mean by up to a point, so this shows no clear loss of quality
from dropping comments. It cannot rule out a small one.

On the two older coding cases, the final wording scored 0.88
(`bugfix-shared-fault`) and 0.86 (`build-design`) over three Claude runs. Every
comment grader passed. The misses were in other graders, with no base run to compare.

## Limits

- The "No rule" revision was a temporary commit: `dd65d6a` without the rule.
- One case, one language, three runs. The small differences between the new
  wordings are noise.
- The script's effect on Claude is unmeasured. Codex ran it in all three runs of
  its first arm. Claude read the instruction and ran it in none, in any arm. Its
  eval shell cannot run version control, which the script needs. The wording did
  the work here.
- `feature-comments` does not grade code quality. Repeat the blind review when
  the comment rule changes.
- The script does not see Python docstrings.
