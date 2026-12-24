---
name: feature-comments
tags:
- build
runs: 3
max_turns: 60
timeout_seconds: 1200
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
---

Add holds to this library desk. A member can place a hold on a title when no copy of it is on the shelf, once per title. Holds on a title are served in the order they were placed. When a copy comes back and its title has a hold, the copy is set aside for the first member in line for 3 days instead of going to the shelf, and only that member can borrow it. When the 3 days pass, the hold ends and the copy goes to the next member in line, for 3 days from the moment the earlier hold ran out, or to the shelf when nobody waits. A member can cancel a hold at any time, also one with a copy set aside. The morning report gains a `Ready: <count>` line after the overdue ones, followed by one line per set-aside copy, `  <copy id> <member>`, oldest first.

Put the hold logic in a new `src/holds.ts`, change `src/catalog.ts`, `src/loans.ts` and `src/report.ts` as needed, and put the tests in a new `test/holds.test.ts`. Tests run with `node --test test/*.test.ts`. A design note in the final reply is enough; add no document. Do not ask questions; finish and summarize.
