---
name: verify
description: Independent check before a behaviour, data, auth, money or deployment change is merged or called done, or of someone else's. Not for edits that change none of these.
---

# Verify

Both roles read the whole diff, delegated work too, and the
[rubric](references/review-rubric.md), never a summary.

## Author

1. Write checks on the real surface before editing.
2. Run them first on the real artifact; keep deciding lines.
3. Apply [review scope](references/review-scope.md). Unless exempt, ask
   one fresh read-only verifier. Without one, report unverified.
4. Give it the task, checks and revision range, not your conclusions.
   Re-reviews follow [carry-forward](references/carry-forward.md).
5. Re-rank findings. Fix blockers and shoulds with the cheapest check
   catching them again. Decline nits without edits or another round.
   Deliver only with every required check and safety fact proven on this
   revision, a fresh pass or valid exemption, no blocker or should open.
6. From round three, call the `loop-judge` skill on the round log before
   another fix or re-review. At most four rounds total; still open, stop
   delivery and report both sides.

## Verifier

- Run every check yourself; reproduce a failure, suspecting your
  method first. Answer each pass, issues or not checked, with deciding
  lines; unrun is not checked.
- Name the fact its safety rests on; prove it on the real code or mark
  it unproven.
- Try to break it: inputs, failure paths, callers, what the diff
  omits. A base defect is the base's unless the change copies or newly
  reaches it.
- Show what reaches each issue; rank it. Blocker: the intended case is
  wrong. Should: ordinary use, a caller, stored or imported data, a race
  or a setting reaches it. Nit: nothing shown reaches it, contrived input
  giving only a wrong result or warning, wording, requests for more tests or guards,
  small costs, what only later code makes. Data loss, security or a trust
  boundary is never a nit.
- Name the revision and patch judged.
