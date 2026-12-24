---
name: build
description: Implement a feature or fix and prepare a checked pull request for review. Use to build, implement or fix, not to explain or plan. Stops before watching or merging.
---

# Build

Own the change through a reviewable pull request, not through landing.

- Establish the requested outcome, observable checks and scope before editing.
- Before the first edit to production code, a fix included, read the
  [principles index](../principles/SKILL.md), then
  [references/design.md](references/design.md), and do its steps; keep its
  note. Report each principle that changed a choice.
- Implement the smallest complete change.
- Run `scripts/new_comments.py <base>`, bundled here, before review and settle
  what it lists. A comment is a smell: look at the code under it first. Drop one
  that repeats the code, or that a simple rename, type or simplification
  replaces. Bad code is worse than a comment: when the fix would be longer,
  indirect or awkwardly named, `--keep` the comment and say why in the pull
  request.
- Use [verify](../verify/SKILL.md) for independent review.
- Prepare a non-draft pull request that follows the project's template and
  your pull request rules: each choice made for the user and how to reverse
  it, why, what changed, checks with deciding evidence, reviewer and revision.
- Report the pull request and revision.

Do not watch, merge, arm automatic merging, close the pull request or write to
the delivery branch; landing is [ship](../ship/SKILL.md)'s. An explicit stop
means no further writes.
