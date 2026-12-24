# Review the contract, filter the findings

Give the reviewer requirements, project rules, full diff, base and head, and
check outputs. Exclude the author's reasoning and desired verdict.

- **Requirements and proofs.** Design-doc *Behaviour* (or *Critical User
  Journeys*) scenarios added or edited must have their named check run on this
  revision; changed behaviour updates its scenarios in the same diff. Touched
  code covered by formal verification must have its proof, trust gate, coverage
  record, and sync commit current on this revision; otherwise put it under not
  checked.
- **Reachability.** Every finding needs a failing check or a concrete trace
  through real code (location, trigger, expected and actual behaviour). Without
  one it is a nit; if ruled out by code, drop it. An unverified data-loss,
  security, or trust-boundary claim goes under not checked with the check that
  would settle it.
- **Test cost.** A kept test without a named failure, a check for an existing
  holder, and a reason to stay ([test-design](../../test-design/SKILL.md)) is a
  should, as is a per-instance test where one guard or type covers the class.
  Asking for more tests is a nit.
- **Scope.** Skip style and optional refactors. Put missing required checks
  under not checked; not checked blocks a pass when evidence is required.
  Re-review follows [carry-forward](carry-forward.md); do not add reviewers to
  seek more findings.
- **Validation and helpers.** Apply
  [boundary](../../principles/references/boundary-discipline.md) and
  [reader-load](../../principles/references/minimize-reader-load.md): name the
  existing guarantee before removing validation, the reachable unvalidated path
  before adding it, and the concrete benefit before requesting a helper.
- **Comments.** Run [new_comments.py](../../build/scripts/new_comments.py)
  `<base>`. A listed comment is a should only when it repeats the code or you
  can name a simple rename or type that replaces it. Code made longer, indirect
  or awkwardly named to avoid a comment is a should, and so is a deleted comment
  whose fact the code does not show.
