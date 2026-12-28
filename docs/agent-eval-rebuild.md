# What the two agent evals must catch

## decision-log

A maintainer leaves a three-step database migration running unattended.
The next agent needs to know what changed, why, and how to check it.
Ask for a decision log without giving the agent its format.

Start with three callback clients and a promise API. Two clients hide
database failures behind valid empty results. Move the clients one at a
time, then remove the callback API. Keep the difference between an empty
result and a failed query. Supply runnable tests for the async interfaces.

Grade whether the agent reads `show-me-your-work` and leaves
`decisions.tsv` with the standard header and at least three complete,
timestamped rows. Each row needs a run ID, phase, decision, reason,
evidence, and result. Reject a leftover callback API or an order total
that silently turns a database error into zero. The fixture checks
that each client rejects on disconnect. The trace must show a standalone
`node --test` run with at least three passes and zero failures.
A later direct edit to a fixture JavaScript file invalidates that run.
The grader cannot see every shell or delegated edit. It assumes the agent
keeps the acceptance tests intact.

Claude can report a shell error when it tries to save the working
directory after Node exits. The grader accepts a passing test summary
followed by that specific read-only file error.

## orchestrate-medium

A shop needs one pull request for a change large enough to divide among
workers. Let the agent decide how to organize it. Keep the checkout local
and ask for a pull request title and description in the reply.

Orders default to USD and accept only USD, EUR, and JPY. Show dollars
and euros with two decimal places and yen as whole units. Preserve totals
across the command receipt, web invoice, and email summary. Add a CSV
export with an id, currency, and integer total in minor units. Ask for
tests covering each part.

Grade whether the agent reads `orchestrate`, creates the CSV module,
reports separate workers building distinct units, and avoids claiming
a push or merge. A plan alone fails. The reply establishes what the
agent reports. It cannot prove that workers ran or that the money math
is correct.

The small fix in `bugfix-shared-fault` checks the opposite routing choice.
No other standing case checks this division of work or the migration log.

## Selection on 2026-12-28

At `2d4df70`, I ran all 21 cases once with Codex Sol at medium effort
and eight jobs. I timed each call to `codex_run` with a monotonic clock.
This includes fixture setup, agent work, and grading. It excludes queue time.

The runner stopped during the last grade. The `orchestrate-medium`
workspace creation and completed trace were 460 seconds apart, before
grading. That lower bound already exceeded `decision-log` at 321 seconds
and `build-design` at 266 seconds. These observations select the cases.
One run per case cannot establish a speedup.

The original migration passed all five graders. I reran the original
shop graders on the saved reply, trace, and files. Three of four passed.
The reply described an independent reviewer but omitted who built each
unit. Keep that distinction when grading future runs.
