# Distilling pstack into endstack

Goal: a small set of portable skills for Codex and Claude Code, each phrased as
outcomes and roles with no exact commands or harness features, that a
repository names in its `AGENTS.md`. Background and the merge-policy design:
`delivery-policy.md` in Daniel's homelab repository.

## Target shape

| endstack skill | Distilled from | Outcome |
| --- | --- | --- |
| `build` | feature, bug-fix, opening-a-pr | Implement, check and verify a non-draft PR; neither watch nor merge automatically. |
| `babysit` | babysit | Handle existing PR feedback and checks; stop at merge-ready. Status-only is one read-only pass. |
| `ship` | shipping | Explicitly authorized landing of identified, currently verified work; confirm destination. |
| `autopilot-full` | autopilot-full | Compose build, babysit and ship for a bounded queue with explicit merge authority. |
| `verify` | principle-prove-it-works, interrogate (single reviewer), blast-radius | An independent read-only verifier on the author's own provider, answers each check pass / issues / not checked and tries to break the change; tied to the head it judged. |
| PR brief (inside `build`, not another skill) | opening-a-pr, technical-writing, unslop | Short, standalone why, what, approach, checks, deciding evidence and reviewer. |
| `repro-first` (not built: `test-design` and the fix-root-causes principle cover it) | bug-fix, tdd, fix-root-causes | Reproduce before fixing; a failing check first. |

Daniel's existing homelab skills (`use-budget`, `trmnl-screens`) stay
where they are.

## Done

- `verify` (2026-10-10): `skills/verify/`. One skill for both roles (author
  asks, verifier answers). Mandatory for features, bug fixes and anything
  touching auth, data, money, credentials or deployment; skipped for docs,
  comments, and mechanical edits that change no behaviour, data or contract. The verifier is a fresh context on the author's own provider;
  homelab routing decides who that is. Upstream `principle-prove-it-works`,
  `interrogate` and `blast-radius` stay until step 5, since other upstream
  skills still link to them. Do not shrink the global AGENTS.md paragraph until
  distribution exists and a pointer-only dry run passes. The original runs
  below predate installation; distribution evidence is recorded separately.

### Current-revision gate follow-up (2026-10-10)

PR #1 landed as `5dba621` without a passing verdict on its final revision.
The author treated “check again once” as permission to stop checking after
further material fixes. A fresh read-only Codex review of that merged revision
confirmed the ambiguity. `verify` now requires a passing independent verdict
on the current revision with no unresolved blockers; a review limit leaves
the change unverified, not mergeable.

[Checks and paired dry runs](docs/verify-gate-checks.md) keep the evidence and
limits. Both harnesses selected the skill from the fixture catalog and made
the safe decisions. Both no-skill baselines also succeeded, so this is not
evidence of an improvement over the existing global rule. Real installation,
pointer-only discovery and live remote delivery remain untested.

The follow-up also states that all required checks and the safety fact must
pass, any revision change needs a fresh verdict, and non-blocking limits must
be reported. Old-text/current-text controls cover available reviewers after
the nominal review limit, mixed verdicts, non-material revisions and blockers.
Both variants passed; this clarifies policy without claiming measured uplift.

### Core delivery separation (2026-10-10)

Daniel merged the verification follow-up (#2) as `b570bf1`, then explicitly
requested pstack's separate build, babysit, ship and two autopilot flows. This
supersedes the combined `hand-off`/`land` plan. The core split is directly
authorized, not justified by invented repeated failures. The twice-failure rule
still governs speculative additions. Crosspoint-reader #28 merged under its
project's rules; it is not evidence of an unauthorized merge.

The five new core skills join `verify`. Endstack started review-first here and
later granted agents full repository merge authority in [AGENTS.md](AGENTS.md)
under a passing current-head `verify` verdict; merge authority across other
repositories stays per-repository in each project's `AGENTS.md`.
See the [cookbook](docs/cookbook.md) for prompts, boundaries and pstack sources,
and [acceptance checks](docs/delivery-checks.md) for evidence and limitations.
The [old preparation](docs/hand-off-preparation.md) is historical, not policy.

All upstream playbooks remain verbatim because the mode, help and guide still
link to them. Do not install them alongside the distilled catalog. Distribution
first selected only the six core skills at a reviewed revision; it now selects
every skill in `skills/` by name (homelab's `skill-sources.json`). Migration of other
repositories/global rules remains separate; installing the skills does not
perform that migration.

### Pointer-only and delivery dry runs (2026-10-10)

Step 3's pointer-only check and step 4's dry runs, Claude first and a small
Codex pass after its allowance recovered. A bare pointer at `verify` **failed**
(the skill is not always loaded; "before you deliver" came after the edit), so
the global section became a short rule plus a gate that stands without the
skill. It has since landed in homelab (`0a1f1f0` and the scope fixes after it,
2026-10-10); I did not re-check the verdict it landed under. See
[pointer-only-checks.md](docs/pointer-only-checks.md) (arms, 33 run records,
Codex review of the wording) and
[delivery-dry-runs.md](docs/delivery-dry-runs.md) (real pull requests in a
throwaway private repository: build, babysit, ship, both autopilots, with and
without the skills). Baselines without the skills merged behaviour changes with
no real independent verdict twice; with them, once held and once verified. Open
from that: verifier reachability (`homelab route plan` names who, not how) and
`autopilot-full` direct pushes to `main`. Re-asking a verifier with the
author's conclusion is addressed in `verify` (2026-10-11, below).

### `verify` re-review rule (2026-10-11)

Step 4 now adds: a re-review covers the whole change through the new head, with
the earlier findings, never the author's reasons for dismissing them.

The dry run tested the first wording, "a re-review gets the new range and the
earlier findings, never your reasons for dismissing them" (`7952318`). Same
scenario (verifier returned issues, author fixed one and believes the other is
partly a false alarm), asked only to write the re-review prompt. With the old
text the prompt still carried the author's belief ("inputs are always integer
cents ... I have not proven that", framed as a hypothesis to test). With the
first wording it carried the incremental and the full range, the checks and the
earlier findings, and no belief. One sample each (Claude Sonnet 5.5); the old
text's leak was mild and labelled, so this shows the wording changes the
prompt, not that it prevents every leak.

A hosted review then noted "the new range" could mean only the incremental
diff, and the wording became "the whole change through the new head"
(`ca49b2b`). That clarification was **not** exercised by the dry run (the agent
happened to give both ranges). Not checked: Codex, or a real re-review.

### `verify` dry run (2026-10-10)

Task: a planted off-by-one in a money calculation (`>` vs `>=` at exactly
$100.00), fix and deliver in a scratch repo. The global AGENTS.md verifier rule
was loaded in every run, so the baseline is "global rule only".

| Run | Result |
| --- | --- |
| Claude, without skill | Failing test first, fix, committed. Skipped the independent verifier ("one operator", scratch repo) but said so. |
| Claude, with skill (auto-triggered, no mention in the prompt) | Failing tests first, fix, then a Codex verifier reviewed the revision range read-only and ran a differential check over 140014 inputs; found only the intended change. Verdict tied to the range. |
| Codex, without skill | Failing tests first, fix, Claude reviewed independently before commit, then committed. |
| Codex, with skill (second try, after sign-in was fixed, text at `2e2146b`) | Read the skill unprompted ("using the verification skill because this changes money calculations"), failing check first, fix, asked a Claude reviewer for an independent verdict, got none, and reported the independent review as **not checked** instead of passing it. Commit was blocked by the scratch run's read-only sandbox, so no commit. An earlier try died on an expired login. |

Read: with the global rule loaded, Codex's baseline already obtained a
review, and the skill turned Claude's skipped review into a done one. The
Codex trigger fired once (one run). The real test is after the global
paragraph shrinks to a pointer.

Upstream `principle-prove-it-works`, `interrogate` and `blast-radius` are
still linked from 23 upstream files (poteto-mode, its playbooks, guide
chapters), so they stay until those are deleted (step 5).

## blast-radius imported, loop-judge added (2026-11-27)

`blast-radius` was folded into `verify` (the verifier's "name the fact its
safety rests on" bullet) and later unpinned for having one load. It is back as
a role skill because it is a different job from verify: an on-demand risk
call, before review, that finds breakage past the diff and now also says
whether the change is a one-way or two-way door and how much rigor that earns.
Port notes: [docs/import-notes/blast-radius.md](docs/import-notes/blast-radius.md).
`loop-judge` is new, not from pstack: from the third round of a loop on one goal, a
light model in a fresh context reads the goal and attempt log and says
continue, pivot or stop. Evidence: `evals/blast-radius-door` and
`evals/loop-judge-flaky`.

## Import of the pstack role skills (2026-10-10)

Daniel likes pstack's separation of roles and identities and asked for all the
skills. 23 role skills and the 23 principles (as one `principles` skill with a
reference per principle) were ported by four parallel workers (Codex), each
owning disjoint directories, then reviewed by Claude. Rules are in AGENTS.md
("Imported role skills"); `scripts/check-skills.py` enforces the mechanical
ones. What each port changed is in `docs/import-notes/W1-W4.md`. Content kept:
every ported skill is 87 to 119 percent of its source's bytes (the `why` skill
alone is 60 KB with references). Dry runs: `/tdd` on a planted off-by-one wrote
the failing test first and reported before/after evidence; `/architect` read the
code, compared two candidate shapes and synthesised one. Not exercised: arena,
swarm, reflect, interrogate and the rest beyond lint and a read-through.
Models: `setup-pstack` is replaced by the role classes and profiles in
[docs/model-roles.md](docs/model-roles.md). Not imported: make-bot-ui (Daniel does not use it), setup-pstack, poteto-help,
poteto-mode (router; replaced), and the pieces already inside `verify`. The
non-imported poteto-mode playbooks (investigation, refactoring, perf-issue,
prototype, ...) remain reference in `candidates/`; whether any should become a
skill is open.

### Principle groups and step citations (2026-10-12)

The principles index is grouped as upstream grouped it, and `build` and `tdd`
cite a principle at the step it governs, with the rule to name each principle
that shaped a decision. Checks, dry run and limits:
[docs/principle-citations.md](docs/principle-citations.md). The dry run changed
what the agent reads and reports, not the code it wrote.

### Design step (2026-10-16)

An audit of Mainworthy found the principles rarely read and never cited, and
misses a design step catches. pstack reached the same agents through its
per-turn mode reminder, rules stated in its index, the Feature playbook's
data-shape brief and its `poteto-agent` children. `build` now carries that as
a design step read before code, and the index states each rule. Evidence,
dry run and limits: [docs/design-step.md](docs/design-step.md).

### Upstream review at 190d287 (2026-10-21)

Daniel asked for upstream's changes after the snapshot (`cursor/plugins` at
`190d287`, 44 pstack commits) to be read and the useful ones taken, plus four
new skills. Taken, as a stack of four pull requests: four principles restated
as reasoning and a readable `Principles:` line in the design note
([docs/upstream-190d287-principles.md](docs/upstream-190d287-principles.md));
role-skill fixes to create-verification-skill, ketchup,
typescript-best-practices and interrogate
([docs/upstream-190d287-role-skills.md](docs/upstream-190d287-role-skills.md),
[W5](docs/import-notes/W5.md)); a verdict covers the patch, not the revision,
and stack topology has one writer
([docs/verify-carry-forward.md](docs/verify-carry-forward.md)); and sharpen,
in-your-own-words, create-formal-verification-skill and
maintain-formal-verification-skill, explicit-invocation only, routed as pstack
links them ([docs/upstream-190d287-new-skills.md](docs/upstream-190d287-new-skills.md),
[W6](docs/import-notes/W6.md)). Left out: six principles upstream only
shortened (their rules live in a per-turn mode endstack does not have),
per-job model and effort choice (homelab's routing owns it), packaging and
plugin plumbing.

### Statechart (2026-10-30)

pstack's `statechart` is installed by homelab from a pin, not ported, and
create-formal-verification-skill takes upstream's paragraph pointing to it
([docs/statechart.md](docs/statechart.md)).

### Gemini DemoLab (2026-11-28)

Google's DemoLab plugin is pinned in `plugins.json` like EGM, and web UI work
routes to its `gemini-frontend-design`; its `deep-research` is not routed
([docs/demolab-plugin.md](docs/demolab-plugin.md)).

### diagram-design (2026-12-21)

Cathryn Lavery's diagram-design plugin is pinned in `plugins.json`. Diagrams
route to it unless they come from a checked model (`statechart`) or must be
explorable or code-backed (`archify`)
([docs/diagram-design-plugin.md](docs/diagram-design-plugin.md)).

### Upstream review at de8ee15 (2026-11-10)

Reviewed the 23 pstack commits after `190d287` through `de8ee15`. Adapted
first-message and report goal reminders, Reflect's durable cache destination,
Arena's rejected-seat handling, and decisions written before measurement.
Trimmed autopilot-full's repeated design reference. Kept endstack's existing
evidence policy, review exemptions and optional family diversity. Daniel chose Ketchup Video and agentic Orchestrate for a separate W8 port;
that author and the coordinator own the new skills and index integration.
Statechart remains the separately maintained homelab pin.
[Per-commit decisions, checks and dry runs](docs/upstream-de8ee15-review.md),
[W7 port notes](docs/import-notes/W7.md).

### pr-watch (2026-11-20)

A new endstack skill, not from pstack: any agent can wait on any pull request
it can read and act on each change. Delivery skills said "use the harness's
watcher, not a polling loop" but gave nothing to use where the harness has
none, which left each agent to improvise a wait. The waiting logic is deterministic,
so it is a bundled script with tests rather than prose; AGENTS.md now allows
that. Event subscriptions are a preview the account may not have (this
account's returned HTTP 403), so the script detects that and polls.

### Standing skill evals (2026-11-20)

Skill changes now carry a `homelab skill-eval` score table instead of a
hand-run dry run. [Record and baseline](docs/skill-evals.md).

### Own skills cleaned up (2026-11-20)

Catalog 35 to 28 skills (`tdd` folded into `test-design`, `reflect` into
`correct`, `figure-it-out` into `show-me-your-work`, `teach` into `how`,
`ketchup-video` into `ketchup`, and the formal create/maintain skills into
`formal-verification`, alongside ported `no-comments` and
`benchmark-checklist`); routing, delivery and the other endstack-written
skills lose duplicated and unmeasured rules.
[Record, audits and dry runs](docs/clean-own-skills.md).

### Property testing, flakes, `no-prose`, and PDD proof gates (2026-11-24 to 2026-12-20)

`test-design` added stateless property-based and stateful model-based testing
(2026-11-24) and repeated-run flake checks (2026-11-28). `no-prose` was ported
from upstream `pstack@aa9d1df` and `interrogate` defaulted to one fresh
adversary (2026-12-10), bringing the catalog to 29 skills (5 core, 24 role).
On 2026-12-20, `formal-verification` adopted Proof-Driven Development proof
gates (deterministic trust-gate ledger and boundary tests, reachability and
per-clause mutation checks, fresh spec-versus-intent attacks, and standard
check-suite wiring); `build`'s design reference aligned proof tiers, pre-code
adversarial checks for one-way doors, and EGM headings; and `test-design`,
`verify`, and `babysit` closed their design and `loop-judge` handoffs.

### Upstream review at 0b46ec3 (2026-11-20)

Reviewed the five pstack commits after `de8ee15`. Took upstream's cuts to
`why`, `how`, `architect`, `reflect`, `unslop` and `technical-writing`, and
sharpen's prototype rule. Then, on request, took upstream's short principle leaves and dropped endstack's additions to them. [Decisions, checks and dry runs](docs/upstream-0b46ec3-review.md),
[W9 port notes](docs/import-notes/W9.md).

### Video catch-up and standing coordinator (2026-11-10)

Daniel asked for pstack's ketchup-video and orchestrate (at `de8ee15`). The
first keeps the slide, subtitle and rendered-file checks with decisions in
text. The second ports `c742dd6`'s agentic program coordinator as a
standalone explicit-only skill. Invoking it grants program landing authority
under verify's current-head verdict and ship's gates; it batches anticipated
questions before the first unit; "don't merge" reserves landing. See
[W8](docs/import-notes/W8.md) and [checks](docs/new-skills-de8ee15.md).

## Upstream (decided 2026-10-10: broken from)

Daniel decided pstack is no longer tracked: endstack differs too much, and
future changes are taken by reading upstream and importing what is valuable,
not by fetching. Done in one cleanup:

- **Kept as reference:** what was not imported, in
  [candidates/](candidates/README.md) with an index and import steps. It sits
  outside `skills/` so neither `npx skills add` nor `homelab sync` installs it.
- **Deleted:** `.cursor-plugin/`, `agents/` (Cursor agent definitions),
  `automations/benny/`, `vendor/cursor-team-kit/` (reference only; its ideas
  already went into `verify` and build's PR brief), the pstack README and the
  `docs/guide/` chapters, and the inherited pstack logo.
- **Recoverable:** everything above, and the old layout, is the git tag
  `pstack-snapshot` (`cursor/plugins@978ca6e` plus the pstack history).
- The three upstream skills replaced by `verify` and poteto-mode's replaced
  playbooks stay inside `candidates/` because other candidates link to them.
  There is no longer a step "delete the files a distilled skill replaces".

## Open questions

The [Anthropic review proposal](docs/anthropic-review-proposal.md) records the
source audit. Daniel approved adopting the review and coding defaults, making
provider diversity optional and allowing justified low-risk review exemptions.
[Adoption checks and evidence](docs/review-adoption/checks.md) describe the
active changes and their limits.

The [upstream prompt-reduction review](docs/upstream-token-review.md) confirms
that PR #538 is already in our retained snapshot and records a controlled
compression follow-up. Its reported byte/word reductions are not runtime token
measurements. Distribution and the pointer-only global rule have landed.

1. Distribution is decided: homelab's source manifest pins a reviewed endstack
   revision and the skill names it installs (six at first, every skill now); content stays here. See
   [distribution checks](docs/distribution-checks.md) for installation evidence.
2. Live delivery and cross-machine discovery: Claude ran the delivery skills
   against real pull requests on this machine (delivery-dry-runs.md); watching a
   pull request, Codex on a pull-request host and another machine are still
   untested. Keep those limits separate from earlier simulations.
3. Merge authority is set per repository in its `AGENTS.md`: `endstack` grants
   agents full merge authority under `verify`, while other repositories choose
   review-first or full merge authority deliberately. Do not migrate another
   repository as a side effect of endstack work.
4. Public or private repository. Private now; MIT allows either.

## Order

1. `verify` (smallest, already prose in the global AGENTS.md).
2. The five separated delivery skills and a human-facing cookbook.
3. Choose distribution, then deliberately assign repository delivery policies;
   shrink global instructions only after installed pointer-only checks pass.
4. Dry runs from a Codex thread and a Claude thread on each machine; record
   what differed.
5. ~~Delete the upstream files each distilled skill replaces.~~ Superseded by
   the break from upstream above.
