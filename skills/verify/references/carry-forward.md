# When an earlier verdict still stands

A verdict covers a patch: the change's diff against its base, not its
revision. Judge by patch.

At each verdict, keep the record [same_patch.py](../scripts/same_patch.py) prints
for the base and head. Before relying on that verdict later, the author runs it
again with `--was` and that record. Exit 0 means the same patch, 1 a changed
one with its files listed. Nothing else carries a verdict.

## Same patch on a new base

The verdict stands. Rerun the required checks at the new revision and confirm
it can still merge. If a listed `base changed` file holds something the patch
calls or depends on (a caller, a function it calls, a shared type, a dependency version), also
run the change's own checks on the combined result: a pass keeps the verdict,
a failure is a finding and needs a fresh verdict. A rebase that needed a
conflict resolution changed the patch; the next sections apply.

## Patch changed only in tests, docs or lint configuration

Two parts, both needed:

- **The earlier results.** Each check the verifier ran against the built
  change still stands if what it ran builds the same at both revisions apart
  from noise. Noise is a difference that also appears between two builds of
  the earlier revision, or an embedded revision id. Report each kind of noise
  with its files, so a reader can check the call. A check with no build
  output, such as a running server or a manual drive, cannot show this:
  rerun it.
- **The new part.** The changed tests, docs or configuration get fresh checks
  and an independent review scoped to them, because the earlier verdict never
  saw them.

## Prose nothing reads as instructions

An edit only to prose that no tool or agent reads as instructions (not a lint
directive, not an agent's rules or skills, which are behaviour) keeps the
verdict. Record that evidence and rerun the required checks.

## Anything else

Apply [review scope](review-scope.md) to the current revision; unless it
exempts the change, get a fresh verdict covering what changed since the last verdict and what that
can affect, with the earlier findings. One verifier is enough after a
conflict resolution or a small fix.
