---
name: ship
description: Land pull requests when the user invokes ship or asks to merge, land or ship them; invoking it is the go-ahead. Not for building, fixing checks, status, planning or keep-going.
---

# Ship

Own only the landing the user authorized.

1. The user invoking this skill by name, or asking to merge, land or ship, is
   the merge authority: land without asking whether to. Take the work they
   name; with none named, the work this conversation built or the current
   branch's open pull request. Ask only if no target or several fit. Your own
   choice of this skill, ownership or a budget never counts. Honor holds,
   later stops and operator-reserved gates.
2. Land only with [verify](../verify/SKILL.md)'s passing verdict or a
   documented exemption, and when [ready_pr.py](scripts/ready_pr.py), given
   the pull request and the revision that verdict covers, exits 0. It decides
   the head, required checks on the current base, unanswered review threads
   and whether the host allows the merge, and names each gap. Answer the plain comments it
   only counts. Where it cannot run, check its `--help` list by hand.
   Otherwise report the gap; do not ask for approval. To wait
   on pending checks, use the harness's pull request watcher if it has one,
   else [pr-watch](../pr-watch/SKILL.md), never a polling loop.
3. Land only the contiguous authorized, verified run from the lowest unmerged
   dependency, one request at a time, using the project's delivery mechanism.
   Do not merge a child into an unlanded parent or arm descendants.
4. Confirm each landed result in the intended destination, not merely that a
   merge was requested. If the remote outcome is unknown, inspect it before
   retrying. Stop at the first gap.

Do not arm automatic merging. Merge permission does not authorize deployment,
destructive operations or unrelated work.
