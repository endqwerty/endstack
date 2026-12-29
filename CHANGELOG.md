# Change log

## 2026-12-29 Update three external plugins

- EGM 0.2.0 adds `/egm` to start or resume a design and supports OpenSpec changes.
- DemoLab 1.3.0 adds `nano-banana-parallax` and `research-visuals`.
- Diagram Design 2.6.295 adds context maps and improves file handling during
  import, validation and export.

## 2026-12-28 — Add `benchmark-checklist` standing eval and ablation

- Added `evals/benchmark-checklist/` (deterministic graders, no LLM judge) and
  removed `benchmark-checklist` from `NO_CASE` (leaving only `autopilot-full`
  and `bro`).
- Bare-vs-full Codex ablation (2 runs/arm) showed `benchmark-checklist` lifted
  outcome scores from `0.75` (`5/6`, `4/6`) to `0.92` (`6/6`, `5/6`), catching
  the missing limiter/end-to-end check on both runs (`2/2` vs `0/2` bare).

## 2026-12-28 — Add `empirical-research` skill and project-setup templates

- Added `skills/empirical-research/` (17 skills: 5 core, 12 role) to vet new
  asks and ideas against a repository's local `design-principles`,
  `project-goals`, and real empirical checks before building.
- Added standing eval `evals/empirical-research/` and routed it in
  `ROUTING.md` (2,899 B, under the 3,100 B cap).
- Added repo-local `design-principles` and `project-goals` starter templates
  and a setup guide in `homelab/templates/skills/`.

## 2026-12-28 — Shrink catalog from 24 to 16 skills

- Deleted five untested low-use or overlapping role skills (`how`, `ketchup`,
  `sharpen`, `arena`, `swarm`) and removed their obsolete routing checks and
  `review-routing` negative graders.
- Moved `typescript-best-practices` out of the global endstack catalog into
  homelab (`templates/skills/typescript-best-practices/`) for copying into
  TypeScript repositories on demand.
- Merged `technical-writing` into `unslop` (single writing skill backed by
  `check_prose.py`) and folded `correct` into `no-prose/references/correct.md`.
- Shrank `ROUTING.md` from 3,022 B to 2,780 B, updated `README.md`,
  `GEMINI.md`, `.agents/skills.json`, `scripts/check-routing.py`, and shrank
  `NO_CASE` in `evals/check-evals.py` from 9 to 3 skills.

## 2026-12-28, Agent evals

- Rebuilt `decision-log` and `orchestrate-medium` from their
  [behavior descriptions](docs/agent-eval-rebuild.md).

## 2026-12-25 — Codex Cloud

- Added a repeatable setup script for Endstack skills and workspace routing.

## 2026-12-24 — Antigravity rules and remote plugin installer

- Added [GEMINI.md](GEMINI.md) with the portable Antigravity rules and model
  routing, inlining [ROUTING.md](ROUTING.md) through `@[Skill routing](ROUTING.md)`.
- Added [.agents/environment.json](.agents/environment.json) and
  [scripts/install-plugins.py](scripts/install-plugins.py) with unit tests.
  The installer clones the pinned plugins from [plugins.json](plugins.json)
  into gitignored `.agents/vendor/` and links their skills and subagents into
  `.agents/skills/` and `.agents/agents/`.
- Updated the Antigravity install section in [README.md](README.md).

## 2026-12-24 — Antigravity skill discovery manifest

- Added [.agents/skills.json](.agents/skills.json) pointing to `skills` so
  Antigravity workspaces and Remote Agents discover the skills in `skills/`.
  It excludes `orchestrate` and `swarm` so Antigravity uses its native
  orchestration and swarm.
- Documented the manifest under Install in [README.md](README.md). Claude Code,
  Codex, `npx skills add`, and `homelab sync` ignore `.agents/skills.json`.

## 2026-12-24 — Comments in new code: rule, check and eval

- The rule in `ROUTING.md` now covers doc comments on code only the repository
  uses, even where nearby code has them. A comment is a smell to look into, and
  bad code is worse than a comment.
- `build` runs the new `new_comments.py`, which lists the comments a change adds.
  The `verify` rubric checks what stays, and also code made worse to avoid one.
- New case `feature-comments`. Eleven graders in `bugfix-shared-fault` and
  `build-design` no longer let doc comments on internal code pass.
- Evidence, and what the 2026-12-22 ablation could not show:
  [docs/comment-evals.md](docs/comment-evals.md).

## 2026-12-22 — Prune redundant skills after Opus 5.6 and Astra 6.3 ablation

- Removed five role skills that both models already satisfied natively (1.00
  bare outcome score on both, or regressed with the skill): `blast-radius`,
  `no-comments`, `interrogate`, `architect`, and `why` (29 skills down to 24),
  along with their five standing eval cases. Kept the two-line inline
  no-comments rule in `ROUTING.md` for new code.
- Dropped `unslop` from the mandatory every-reply route and marked it
  explicit-invocation (`disable-model-invocation: true` and
  `agents/openai.yaml`); docs, pull requests, and commit messages still route
  to `technical-writing` and `unslop`.
- Trimmed `verify/references/review-rubric.md` and the boundary-routing
  paragraph in `formal-verification/SKILL.md`.
- Evidence: [docs/2026-12-22-model-upgrade-ablation.md](docs/2026-12-22-model-upgrade-ablation.md).

## 2026-12-21 — Decidable rules move from skill prose into scripts

- `ship` and `babysit` ask the new `ready_pr.py` whether a pull request may
  land. `verify` compares patches with `same_patch.py`. `unslop` and
  `technical-writing` run `check_prose.py`. The prose those replace is gone.
- `show-me-your-work`: `log.sh` takes a run id and writes a `run` column, which
  replaces the `start` row rules. It refuses a log with the old columns.
- `scripts/check.py` runs every check and CI runs it on each pull request. New
  checks cover unmentioned files, untested scripts, the README's skill table and
  counts, and skills with no eval case. New cases: `docs-readme`, `decision-log`.
- What stayed prose, and the evidence:
  [docs/no-prose-own-skills.md](docs/no-prose-own-skills.md).

## 2026-12-21 — diagram-design plugin for figures

- `plugins.json` pins `diagram-design@diagram-design` at `70eafe3`; homelab
  installs it into Claude Code, Codex and Antigravity. `ROUTING.md` sends
  diagrams to it, except checked-model states and bug paths (`statechart`) and
  explorable or code-backed ones (`archify`). Two other bullets lose a few
  words to pay for it, so the index stays under its 3,100-byte cap.
- New case `diagram-figure`. Review, costs and evidence:
  [docs/diagram-design-plugin.md](docs/diagram-design-plugin.md).

## 2026-12-20 — PDD proof gates, pre-code adversarial alignment, skill handoffs, and merge authority

- `formal-verification` and its `create.md`, `maintain.md`, and `report.md`
  references adopt Proof-Driven Development proof gates: a deterministic trust
  gate that fails on unapproved solver escape hatches (`admit`, `sorry`,
  `assume`, `axiom`, external-body wrappers missing a `TRUSTED:` reason) paired
  with runtime boundary tests via `test-design`, reachability plus per-clause
  mutation checks, a fresh read-only spec-versus-intent attack pass, and
  standard check-suite or sync-commit drift wiring. Added standing eval
  `evals/formal-verification-pdd/`.
- `skills/build/references/design.md` checks for existing design docs and
  project-local formal verification checks during Ground, assigns domain
  invariants to proof tiers (types, formal verification, property or stateful
  model tests, examples), requires a fresh pre-code adversarial or
  `blast-radius` check on one-way doors and cross-module plans without a design
  doc, and aligns `Detailed Implementation Plan` and *Critical User Journeys*
  headings with `egm-draft` and `egm-review` while keeping
  `docs/design/<short-name>.md`. `skills/verify/references/review-rubric.md`
  accepts *Critical User Journeys* and checks covered formal verification and
  trust-gate runs.
- `skills/test-design/SKILL.md` routes bug fixes that alter a data shape, state
  transition, retry path, or one-way door through `build/references/design.md`.
  `skills/verify/SKILL.md` and `skills/babysit/SKILL.md` call `loop-judge` from
  round three of repeating review or failing-check loops. Added standing eval
  `evals/babysit-loop/`.
- Reconciled per-repository merge authority across `AGENTS.md`,
  `docs/cookbook.md`, and `DISTILL.md` (`endstack` grants agents full merge
  authority under checks and a passing current-head `verify` verdict, while
  other repositories set their own merge rules), and brought `DISTILL.md` up to
  the 29-skill catalog.

## 2026-12-10 — Port `no-prose` and add eval hygiene controls

- Ported `no-prose` from upstream `pstack@aa9d1df` (`skills/no-prose/`,
  `docs/import-notes/no-prose.md`), routed it in `ROUTING.md`, and added
  standing eval `evals/no-prose-audit/`.
- Added eval hygiene controls (preregistration, negative-control cases,
  swapped-order pairwise judging with verbosity-bias checks, and transcript
  adherence/contamination audits) to `evals/README.md`.

## 2026-12-10 — Single fresh adversary by default in interrogate

- `interrogate` now defaults to one fresh adversary on the author's own
  provider instead of stacking two identical adversaries. Parallel adversaries
  are used only when a large scope splits cleanly by disjoint area or attack
  surface, matching `blast-radius`.

## 2026-11-28 — No flaky tests

- `test-design` keeps a test only when it passes repeated runs; a failure there
  is a flake to fix at its cause. `references/changing-the-suite.md` adds a
  project check that reruns the test files a change adds or touches and fails
  on any failure, so a new flake cannot merge.
- `evals/loop-judge-flaky` is also tagged `test-design` and grades that the
  fix was proven by repeated runs.
- `evals/test-design-properties`' routes grader asks only about `routes.ts`;
  the old "stick to example-based tests" wording was read as covering every
  module and failed a reply that met it.

## 2026-11-28 — Gemini DemoLab plugin for web UI work

- `plugins.json` pins Google's DemoLab (`demolab@demolab` at `6a5e364`);
  homelab installs it into Claude Code, Codex and Antigravity.
  `ROUTING.md` routes building or restyling a web page or web app UI to its
  `gemini-frontend-design`; its `deep-research` is not routed. The routing cap
  rises to 3,100 bytes for the new route.
- `check-routing.py` exempts backticked plugin skill names from the
  provider-name scan; `check-evals.py` accepts plugin skills as tags. New case
  `frontend-landing`. Evidence: [docs/demolab-plugin.md](docs/demolab-plugin.md).

## 2026-11-27 — Eval judges: one judge for every arm, criteria that ask one thing

- `evals/check-evals.py` rejects an llm criterion that does not start "Does
  the reply" or "Does the final reply" (the judge reads the reply, not the
  change) or that asks for a shown command or output (a regex grader's job).
- `interrogate-pager`'s three llm graders ask one plain positive question each
  and lose their "with-command" suffix; `reply-shows-commands` still checks the
  commands. Re-judged on every stored reply: all pass, a made-up reply with no
  findings fails all three.
- `evals/README.md` gains "Judges": homelab's judge grades every arm,
  including Claude's, after a re-judge of 174 Claude-arm verdicts flipped 26.
- Trim pass: `ROUTING.md` keeps every route (the candidates traded a tested
  trigger for under 80 bytes) and its cap returns at 3,000 bytes.
  `verify`'s review scope says a provider that cannot review reports the work
  unverified, matching the global rules; DISTILL.md drops the stale
  different-provider and `use-gpt-budget` wording.

## 2026-11-27 — blast-radius with a door call, loop-judge, same-provider review

- `skills/blast-radius/` is imported from the pstack candidate and routed. It
  keeps upstream's method (find breakage past the diff, prove the one fact the
  change is safe because of by running real code) and adds a one-way or
  two-way door call and a rigor call that combines radius and door. Port notes
  in `docs/import-notes/blast-radius.md`.
- `skills/loop-judge/` is new: from the third round of a loop on one goal (retries,
  fix and rerun, hill climbs, review rounds), a light model in a fresh context
  reads the goal, budget and attempt log, never the author's case, and answers
  continue, pivot or stop with one reason. Two pivots without progress is a
  stop; a verdict grants no authority.
- `ROUTING.md` routes both. It is 2,991 bytes, and `scripts/check-routing.py`
  has no byte limit (`MAX = None`) until the next trim pass sets one again;
  tests cover both states.
- `evals/blast-radius-door` and `evals/loop-judge-flaky` grade the two skills.
- Review stays on the author's own provider. `verify`'s review scope, `arena`,
  `interrogate`, show-me-your-work's audit review, `blast-radius` and the
  skill rules in `AGENTS.md` ask for a fresh context on the author's provider,
  not a different model family; `blast-radius` splits a wide change by area
  instead of asking several models the same question. Tune one reviewer rather
  than adding more. Homelab's global rules and router change to match.
  Evidence and the review record: `docs/review-flow.md`.
- `test-design` guards a class of mistakes before testing instances: make it
  impossible (a type, a required argument), else one check over the whole
  repository, and test only what neither can express. Its report lists every
  added test with the failure it names, the holder search and why it stays.
  "Changing the suite" moved to `references/changing-the-suite.md` to fit the
  size limit.
- `verify`'s rubric makes an added test without that accounting, or a test
  per instance where one guard would hold the class, a should; asking for more
  tests stays a nit.
- `evals/test-design-guard` and `evals/verify-test-bloat` grade both.

## 2026-11-24 — Property-based and model-based testing in test-design

- `skills/test-design/SKILL.md` adds step 4 under "Before writing a test" to
  pick between examples, stateless property-based tests, and stateful
  model-based tests, linking to the new on-demand reference
  `skills/test-design/references/property-and-model-testing.md`.
- `skills/test-design/references/property-and-model-testing.md` defines when to
  use stateless properties (round-trips, idempotence, conservation, reference
  equivalence) and stateful model tests (generated command sequences checked
  against a small reference model), when to stay with examples, and guardrails
  (independent oracle, targeted generators, pinned seeds and bounded runs in the
  every-change suite, shrinking with regression pins, proving the check fails on
  a broken variant).
- `skills/formal-verification/SKILL.md` points to `test-design` when sampled
  inputs or generated command sequences against the real code are enough,
  reserving formal verification for exhaustive checks up to a bound, every
  interleaving, or unbounded proofs.
- `evals/test-design-properties` checks that an agent picks stateless
  property-based tests for a cent allocator, stateful model-based tests for a
  TTL cache, example tests for HTTP route wiring, and the reference's
  determinism, oracle, and regression or broken-variant guardrails.
- `evals/formal-verification-boundary` checks that an agent routes a
  single-process LRU cache to stateful or property-based testing via
  `test-design` and keeps a concurrent lease protocol in `formal-verification`.

## 2026-11-22 — EGM plugin in place of its port

- Delete `goldfish`, `interview` and `drift`, the 2026-11-17 port of Google's
  Elephant-Goldfish Model. Design work uses the EGM plugin itself, a sibling
  dependency pinned by commit (`8b1553f`) in the new root `plugins.json`, which
  homelab reads to install it; nothing is vendored. Why:
  [docs/egm-plugin-trial.md](docs/egm-plugin-trial.md).
- ROUTING.md: a feature shaped by the user's intent goes `egm-brainstorm`,
  `egm-draft`, `egm-review`; `egm-lite` is optional for a change; design docs
  against code `egm-drift-report`; agent rules on a fresh agent
  `egm-review-loop`; EGM keeps its gates unless the project's rules say to run
  it unattended, as endstack's AGENTS.md now does. The index limit goes from 2,650 to
  2,800 bytes (now 2,797) rather than trimming unrelated routes.
- `build`'s design reference tests the doc with `egm-review` and resolves
  findings with `egm-resolve`, unattended only where the project's rules say so.
- `scripts/check-routing.py` reads `plugins.json` and rejects what homelab's
  sync rejects (its `read_manifest`: exact keys, safe and distinct names, one
  plugin per marketplace, a URL or absolute repository, a full commit hash, no
  symlink). It counts the listed skills as external (routed at most once, not
  required) and rejects one that is also in `skills/` or listed by two plugins.
- `bugfix-shared-fault`'s test-order graders accept a test command after
  `set ...` or `cd ...` ended by a newline, which Codex's EGM run used. A
  statement may end in a `#` comment only before a newline, and text after `#`
  on a test command's line is not part of it. `tests-pass-at-end` counts only
  a test command at the start of a command, both for the passing run and for a
  later run that would undo it, so a test command inside `echo` or a heredoc
  neither passes nor vetoes a pass.

## 2026-11-22 — orchestrate for medium and large changes

- ROUTING.md routes a change of three or more verifiable units, or several
  pull requests, to `orchestrate`; it is no longer named-only. Routed, it
  grants no landing: only naming it or an explicit request to merge does,
  and `scripts/check-routing.py` requires "explicit" in its bullet.
- `orchestrate` does build's design itself, splits the work into units by its
  Order step, and gives each unit to a fresh worker; one pull request's units
  run one after another, one writer at a time. Fewer than three units in one
  pull request: build it yourself.
- The index limit is 2,650 bytes (was 2,500); the index grew 137 bytes, to 2,627.
- `evals/orchestrate-medium`; `bugfix-shared-fault` checks a small fix does
  not load orchestrate. [docs/routing.md](docs/routing.md).

## 2026-11-20 — principles load again

- `build` reads the principles index before the first production edit, a fix
  included, and reports each principle that changed a choice; design.md's
  settled-fix path keeps step 1; `test-design`'s bug fix reads the index,
  traces the cause per fix-root-causes and reports the principles used. #43 had cut all three.
- `build-design` and `bugfix-shared-fault` grade a read of the index before the
  first source edit and a principle named in the reply.
  [docs/principles-loads.md](docs/principles-loads.md).

## 2026-11-20 — pr-watch

- `skills/pr-watch/`: a hidden skill for waiting on any pull request, the
  user's or anyone's, with a bundled read-only script
  (`scripts/watch_pr.py`, standard library, tests beside it). It takes a
  snapshot, listens for pull request events when the account has them and
  polls with backoff when not, prints one line per change, and exits 0 when an
  `--until` condition holds, 3 when the pull request closes unmerged while
  waiting for a merge, 8 on timeout and 2 on errors.
- ROUTING.md routes waits on a pull request to it; babysit, ship and
  autopilot-full use it when the harness has no pull request watcher.
- AGENTS.md: a script a skill needs ships inside the skill with tests;
  machine-specific tooling stays in homelab.
- `evals/pr-watch-wait`: an agent asked to wait for a merge runs the script
  with `--until merged` and no `--timeout` or one of whole hours or at least
  60 whole minutes, not a sleep loop, and
  writes nothing to the pull request.
- Review fixes: the event listener is registered before it starts and its
  process group is killed on exit; each check that finishes and each new
  comment (by id) is reported, and after a push every check on the new head
  counts as new; every `gh` call and the listener probe are
  bounded by the remaining `--timeout`; `--interval` is capped at 5m; the
  tests do not depend on `sys.executable`.

## 2026-11-20 — Short eval checks

- AGENTS.md: a skill or routing PR runs only the touched skills' cases (for a
  routing change, the skills its changed lines name), once each, in parallel
  (`homelab skill-eval --runs 1 --jobs <4 x cases> --case ...`); one or two
  cases take about ten minutes; more runs only to confirm a surprising
  difference.
- evals/README.md: the usual PR command and a Time section.

## 2026-11-20 — Standing skill evals

- `evals/`: ten cases (ship, build, routing, bug fix, interrogate,
  no-comments, unslop, principles, why, architect) turned from earlier dry
  runs, with 69 graders; `evals/check-evals.py` validates them.
- AGENTS.md: skill and routing changes carry the `homelab skill-eval main HEAD`
  score table in the PR instead of a hand-run dry run. Baseline and findings:
  [docs/skill-evals.md](docs/skill-evals.md).

## 2026-11-20 — Endstack's own skills cleaned up

- 35 skills to 28: `tdd` into `test-design`, `teach` into `how`, `reflect`
  into `correct`, `ketchup-video` into `ketchup`, the two formal-verification
  skills into `formal-verification`, `figure-it-out` into
  `show-me-your-work`; `recall` back to `candidates/`.
- ROUTING.md: `how`/`why` only when asked; no "every task, first: swarm".
- Delivery, test-design, interview, goldfish, drift, orchestrate and the
  principles index lose duplicated and unmeasured rules; three unread
  principle leaves go. [Record](docs/clean-own-skills.md).

## 2026-11-20 — Endstack additions dropped

- `interrogate` takes upstream's run-proven version; its four references go.
- Low-evidence additions go from `typescript-best-practices`,
  `technical-writing`, `tdd`, `swarm`, `correct`,
  `create-formal-verification-skill` and `arena`; `ketchup` and `no-comments`
  take upstream's wording and exception list.
  [Record](docs/upstream-0b46ec3-review.md).

## 2026-11-20 — Shorter principle files

- `principles/references/`: the 13 leaves upstream shortened take its bodies
  verbatim and five fragments are rewritten short, 33.3 KB to 15.6 KB.
  Endstack-only rules are dropped. Reverses #41's decision to keep them long.
  [Record](docs/upstream-0b46ec3-review.md).

## 2026-11-20 — Upstream cuts through 0b46ec3

- `why`, `how`, `architect`, `reflect`: one short file each, as upstream cut
  them; their worker prompts, rosters, templates and source playbooks are
  deleted. `architect` sends large or contested designs to `arena`.
- `unslop` and `technical-writing`: upstream's shorter bodies; rule numbers
  stay, `references/style-layers.md` is folded in.
- `sharpen`: the rewritten prompt asks to prototype choices an experiment can
  settle. `recall`, `teach` and `build`'s design step stop pointing at removed
  parts.
- Not taken: the shorter principle leaves, model routing, poteto-mode and
  statechart changes. [Review](docs/upstream-0b46ec3-review.md).

## 2026-11-18 — Agents merge their verified PRs

- AGENTS.md: agents merge their own checked, independently verified PRs with
  `gh pr merge --merge --match-head-commit`; the review-first rule that left
  merging to Daniel is gone. `gh` works where it is logged in (omarchy); the
  earlier "use git, not gh" note came from an SSH session on the Mac, where the
  locked login keychain hides `gh`'s token, so a session without a valid login
  falls back to `git` and a compare URL.

## 2026-11-18 — `hard` is for long-horizon and large-scope work

- docs/model-roles.md: hillclimbs move from `author` to `hard`, and `hard`
  is described as long-horizon or large-scope work (hillclimbs, multi-phase
  or campaign-sized changes, large design panel seats) rather than "hardest
  tasks". Matches homelab's `agents/AGENTS.md`.
- docs/model-roles.md: Gemini is a routed provider again (Neon at the Opus
  and Sol tier, Carbon at the Astra and Fable tier), and every change is
  verified by the other two providers.

## 2026-11-17 — Kiro install target

- README: the `npx skills` install adds `-a kiro-cli`, which writes
  `~/.kiro/skills` (read by the Kiro IDE and CLI). Kiro ignores
  `disable-model-invocation` and `agents/openai.yaml`, so its catalog lists all
  35 descriptions.
- `unslop`: description quoted. Its unquoted `: ` was invalid YAML, so
  `npx skills` skipped it for every agent. `check-skills.py` now flags an
  unquoted frontmatter value holding `: ` or ` #`.
- AGENTS.md: use `git`, not `gh`, in this repository; the SSH remote has the
  right account.

## 2026-11-17 — lessons from landmines

Taken from [interfere-inc/landmines](https://github.com/interfere-inc/landmines),
lint rules that block the shortcuts agents take to get checks green.

- `test-design`: wait on a signal (the operation, or a promise the recording
  handler resolves), not a poll against a deadline; retrying a flaky test or
  raising its timeout hides the defect and is not a fix.
- `no-comments`: a *What may stay* section in place of the lost Comment
  Sicko exception catalog: tool directives, one-line `WARNING:` comments for
  hazards in things we cannot change (surviving keeps are rewritten into that
  form), and interface docs on an exported public API.
- `typescript-best-practices`: annotate return types on exported functions
  and public methods as callers should see them, let local helpers and
  callbacks infer, and defer to a project's own lint or convention.
- `check-skills.py` and `check-routing.py`: every problem names its fix, so
  the agent that trips a check repairs it in the same pass.
  Evidence and dry run: [docs/landmines-lessons.md](docs/landmines-lessons.md).

## 2026-11-17 — EGM review stages, concept brief and drift

Ported from Google's Elephant-Goldfish Model (`72d06f5`); what each port
kept and dropped is in [docs/import-notes/egm.md](docs/import-notes/egm.md).

- `goldfish` reviews a design doc in five stages with eight reviewer roles
  (zoom out, design pattern, comprehension, design critic, structure, style,
  implementation readiness, codebase details) and a merging worker that
  writes each stage's report to a file. The critic and readiness loops stop
  after two clean rounds in a row, at five rounds, or on churn. Findings are
  fixed, contested with evidence the reader could see, escalated to the user,
  or declined; comprehension gaps cannot be contested and ranks cannot be
  changed. Agent instruction files keep one goldfish with three passes.
- `interview` asks one question at a time, writes a brief file that seven
  concept reviewers critique, and reconciles the design doc against it
  before deleting it.
- `build`'s design doc gains *Goals* and *Non-goals*.
- Add explicit `drift`: compare each design doc's scenarios and plan with
  the code and its checks, report only differences, and say which side
  should change.
  Evidence and dry run: [docs/egm-port.md](docs/egm-port.md).

## 2026-11-16 — design docs carry behaviour scenarios and become the spec record

- `build`'s design doc gains *Behaviour* (numbered "when … then …"
  scenarios, each naming the test or command that proves it, in place of
  *Checks*) and *Tasks* (ordered units marked done or open, so a new session
  resumes from the doc). Before the final verify pass, in their own commit, *Implementation*
  and *Tasks* are deleted and *Plan* describes the shape as built; the rest
  stays as the feature's spec record, and later behaviour changes edit its
  scenarios in the same change. Tests and code win where they disagree.
- `goldfish`'s critic pass on a design doc also asks what a domain expert
  would add and which scenario is missing or has a check that could pass
  while it is false.
- `verify`'s rubric treats a design doc's scenarios as requirements.
- `interview`'s "how done is judged" answers become those scenarios.
  Evidence and dry run: [docs/design-doc-specs.md](docs/design-doc-specs.md).

## 2026-11-16 — test-design

- Add explicit `test-design`: before writing a test, name the reachable
  failure and who acts on it, find the test that already holds the fact, make
  the code cheap to check, choose the cheapest layer, prefer an invariant and
  place the test by cost; then prove it and keep it only when it earns its
  place. Covers flaky tests, deleting overlapping tests and scaling checks to
  what a failure costs. Routed for adding, keeping, moving or deleting a test.
- `tdd` takes its keep and drop rules from `test-design` instead of its own
  copy, and keeps removing a dropped test in its own last commit.
- ROUTING.md trimmed from 2,600 to about 2,460 bytes with every route kept,
  and its limit lowered to 2.5 KB. Dry run in [docs/routing.md](docs/routing.md).
- Source: the owner's testing feedback in Mainworthy threads, 2026-10-25 to
  2026-11-16. Evidence and dry run: [docs/test-design.md](docs/test-design.md).

## 2026-11-16 — sharpen keeps what changes the result

- `sharpen` states the user's goal first and keeps only what would change
  that result or how far it can be trusted, most important first; the rest is
  dropped. New deliverables become proposals that stay out of the prompt until
  taken. What the user asked for stays required, tentative ideas stay
  optional, a question stays a question, and the
  agent decides what evidence can settle and asks only what the user alone
  can answer. In past sessions every question came back as a list and every
  answer went into the prompt. Evidence and dry run:
  [docs/sharpen-scope.md](docs/sharpen-scope.md).

## 2026-11-14 — correct writes plain rules, not quotes

- `correct` and the `principles` lesson reference record a preference or a
  requested rule as a plain instruction, without the user's quotes or dates.
  The user is named only when a rule grants authority or settles credentials,
  money or safety. Quoted rule tables cost tokens on every request and rarely
  changed what an agent did. Dry run: in the pull request.

## 2026-11-13 — interview, goldfish and design docs in the tree

- Add explicit `interview`: before designing a feature shaped by the user's
  intent or taste, ask questions in small batches with assumed defaults,
  challenge assumptions, ask how done is judged, propose the first design
  yourself, then write the design doc. Without the user, record the assumed
  answers as open questions and flag them in the pull request.
- Add explicit `goldfish`: give a design doc or agent instruction file to
  fresh read-only readers (comprehension, critic, readiness on realistic
  tasks); fix blockers and shoulds in the document and rerun with new
  readers until only nits remain.
- `build` design reference: a new feature or change of shape gets a design
  doc in the repository (`docs/design/<short-name>.md` unless the project
  names a place) with Problem, Plan, Alternatives, Implementation, Checks and
  Open questions, tested with `goldfish` before the first production edit.
  The pull request still carries the design note and links the doc.
- ROUTING.md routes features to `interview` and documents to `goldfish`,
  with wording trimmed elsewhere to stay within 2.6 KB.
- Source: Daniel's review of Dave Rensin's "Elephants, Goldfish and the New
  Golden Age of Software Engineering" (2026-04-27). Dry run:
  [docs/interview-goldfish.md](docs/interview-goldfish.md).

## 2026-11-11 — Open hidden skills by file; unslop visible

- ROUTING.md: open a listed skill by name, any other by reading its SKILL.md,
  never through a skill tool. Claude Code refuses its skill tool for a hidden
  skill and tells the agent not to work around it; real sessions hit that refusal seven
  times and recovered once.
- `unslop` is visible again (no `disable-model-invocation`, no
  `agents/openai.yaml`), with a description naming when to use it. Hidden,
  Claude Code agents loaded it in 4% of sessions against 81% for Codex.
- Evidence and dry run: [docs/hidden-skill-loads.md](docs/hidden-skill-loads.md).

## 2026-11-10 — Invoking ship is the go-ahead

- `ship`: the user invoking it by name, or asking to merge, land or ship, is
  the merge authority; it lands without asking whether to. With no target
  named it takes the work the conversation built or the current branch's pull
  request, and asks only when none or several fit. Gates still stop it and it
  reports them instead of asking. The agent choosing ship on its own still
  grants nothing. Daniel: "Invoking the skill should mean ship in the future."
  Dry run: [docs/ship-invocation-check.md](docs/ship-invocation-check.md).

## 2026-11-10 — Review upstream through de8ee15

- Add explicit-only `ketchup-video`: the ketchup catch-up as a checked,
  silent, subtitled slide video, with the user's decisions as text.
- Add explicit-only `orchestrate`: one standing thread coordinates a
  multi-day program through delegated owners and independent verifiers.
  Invoking it grants program landing authority (Daniel: "Make orchestrate have
  landing authority. It should be even more autopilot."); it asks anticipated
  decisions up front with defaults and never asks whether to merge;
  "don't merge" reserves landing. ROUTING.md lists both as only-when-named.
  [Ports, dry runs and limits](docs/new-skills-de8ee15.md), [W8](docs/import-notes/W8.md).
- Restate the task goal in first messages, briefs, PR rationale and final
  reports through technical-writing. Reflect shows a durable destination
  before approval and edits a copy instead of an installed cache.
- Arena handles rejected runner seats without silently presenting one
  surviving attempt as a complete comparison. Measurements name the
  decision and noise floor before running.
- Trim autopilot-full's repeated design-reference instruction. Keep local
  evidence and review exemptions. Daniel chose Ketchup Video and Orchestrate
  for the separate W8 port. [Decisions and checks](docs/upstream-de8ee15-review.md),
  [port notes](docs/import-notes/W7.md).

## 2026-11-02 — Review findings need evidence; interrogate drops its dissenter

- `interrogate`: no extra reviewer to argue against a unanimous verdict. A
  finding reaches Act on or Consider only with checkable evidence (a
  reproducer or a step-by-step trace; for a structural finding, the code it
  names and a simpler version with the same behaviour); otherwise it is Noted, and an unsettled data-loss,
  security or trust-boundary finding goes in Consider, marked unproven, with
  the check that would settle it. The reviewer prompt asks for that evidence.
- `verify`: a finding with no failing check or code trace behind it is a
  nit; the rubric defines that evidence and sends an unbacked safety finding
  to not checked.
- `arena` keeps its dissenter, which builds and scores a competing design.
  Why, and the dry runs:
  [docs/2026-11-02-evidence-over-dissent.md](docs/2026-11-02-evidence-over-dissent.md).

## 2026-10-31 — tdd decides whether a test stays

- `tdd` step 7: once a failing test has proved the fix, keep it only when a
  plausible later change to code that stays could bring the bug back
  unnoticed. Otherwise (a one-time script retired after its run, a removed
  path, a restated value) remove it in its own last commit, so the history still shows
  it fail and pass. The final response names what stayed and what was
  dropped. A migration new databases still run counts as code that stays.
  `build`'s design step and the sequence-verifiable-units principle
  say the same in one sentence each. Dry run:
  [docs/tdd-keep-tests.md](docs/tdd-keep-tests.md).

## 2026-10-30 — Statechart for checked state diagrams

- create-formal-verification-skill tells a generated TLA+ skill to read each
  result with `statechart`, pstack's checked Mermaid statechart, which homelab
  now installs from a pin. Upstream's paragraph, with a name for its link.
- ROUTING.md: a state diagram drawn from a checked model or showing a bug path
  goes to `statechart`, a picture to `archify`. `check-routing.py` accepts
  those two external names. Why not consolidated, and dry runs:
  [docs/statechart.md](docs/statechart.md).

## 2026-10-28 — Adopt fresh review, exemptions and boundary defaults

- `verify`: deterministic checks first, one fresh initial reviewer, provider
  diversity optional, evidence-backed findings and no stylistic fix loop.
  Recorded low-risk exemptions skip model review, never required checks.
  Sensitive and agent-instruction changes still require review.
- `ship` accepts documented review-scope exemptions, including qualified
  bounded behavior changes, instead of limiting them to nonbehavioral edits.
- Principles: validate unknown values once at the owning boundary, trust
  established guarantees, retain useful single-use helpers, and catch only
  for recovery, boundary translation or necessary context. Remove the old
  unconditional trust and automatic pure-function extraction instructions.
- Evidence and paired dry-run limits: [adoption](docs/review-adoption/checks.md).

## 2026-10-27 — Review-policy evidence and an unapplied proposal

- [Anthropic review proposal](docs/anthropic-review-proposal.md): checked
  primary sources, recent local review evidence, and exact proposed wording
  for fresh context and filtering findings. Two isolated dry runs found the
  same defects and declined the same suggestions under both policies.
  No measured improvement or savings; active skills and global rules unchanged.

## 2026-10-27 — The cheapest check that catches a finding

- `verify`: the author fixes blockers and shoulds "with the cheapest check
  catching them again", so a finding seen in a browser whose cause is pure
  logic gets a unit test, not a browser test. Dry run:
  [docs/verify-cheapest-check.md](docs/verify-cheapest-check.md).

## 2026-10-27 — Ranked findings, fewer rounds; "full send" and "full stop"

Daniel found the review loops tedious and mostly nitpicking and asked whether
tstack fits better. Measured on 188 merged pull requests, and replayed on
three past Mainworthy rounds:
[docs/tstack-evaluation.md](docs/tstack-evaluation.md).

- `verify`:
  - the verifier names what reaches each issue and ranks it blocker, should
    or nit, and the author re-ranks; a contrived input that only gives a
    wrong result or warning is a nit, while data loss, security or a trust
    boundary never is;
  - a nit is fixed only if small; declining it starts no round, and a fix
    follows carry-forward;
  - a re-review covers the change since the last verdict;
  - a blocker or should still open after two rounds stops the fixing: the
    author rethinks the approach (would another one, or a smaller change,
    avoid what the findings share?), then gets at most two more rounds
    before delivery stops with both sides reported (Daniel: "limit reviewers
    to 2 rounds and if there are still issues, for the agent to pause and
    rethink before trying again");
  - a check the verifier could not run is "not checked", never an issue.
- `babysit`, merged with tstack's `babysit-pr`:
  - every finding from a person or a bot, earlier pushes included, gets a fix
    or a written reason;
  - prefer fixes that delete or narrow code;
  - decline nits as follow-ups, and say nothing when nothing needs doing;
  - rerun checks when the base changed files the pull request touches.
- `ship`: every finding, a bot's included, is answered before landing;
  "autopilot" or "full send" on the work counts as an explicit request.
- `autopilot-full`: "autopilot" or "full send" on named work authorizes the
  work and its landing, and nothing waits for Daniel's approval ("If I want to
  give approval. I'd just not use the word autopilot"). `verify`'s
  independent pass still gates each merge.
- ROUTING and AGENTS.md: "autopilot" or "full send" on a change runs
  `autopilot-full`; "full stop" means build and babysit to ready, unmerged
  (before, `main` read "full stop" as an explicit stop). Homelab's copy of
  ROUTING in `agents/AGENTS.md` must follow when this lands.

## 2026-10-27 — A finding names what reaches it

Daniel asked twice in Mainworthy for fewer guards against states the design
rules out; agents kept adding them. Of 32 guards sampled there (30 asked for
by a verifier or the audit), 4 guarded nothing reachable; each rested on a bad
outcome with no present path to it ("a future parser could…"), three in a
finding and one in the author's own reasoning.

- `verify`: the verifier reports an issue only with what reaches it in this
  revision (input, a caller, stored or imported data, a race, a setting it
  accepts); what only later code makes is a note. The author fixes reachable findings. Wording
  trimmed to stay under the core size limit, with no change in meaning.
  Evidence and dry run: [docs/verify-reachable-findings.md](docs/verify-reachable-findings.md).

## 2026-10-23 — Fewer skills; corrections are classified; panels get a dissenter

From a review of how agents built Mainworthy: tentative remarks became fixed
rules, a first measurement became a ceiling, a Principles line became a parsed
CI gate, and unanimous panels went unchallenged.

- Dropped `autopilot-stack`, `automate-me`, `in-your-own-words`,
  `create-verification-skill` and `maintain-verification-skill`: unused in
  Daniel's transcripts (no project ever got a verification skill). Five core
  delivery skills remain. `autopilot-full` without landing authority builds
  each item and leaves landing to the user.
- ROUTING: every task first decides whether to `swarm`; `benchmark-checklist`
  covers any timing number reported, compared or turned into a limit.
- `correct` and `encode-lessons-in-structure`: classify a correction as a
  defect, preference or experiment; only a defect gets a guard, and a guard
  must cost less than the mistake. Preferences keep the user's words and stay
  open; a first measurement is a baseline. Before 1.0 any product or technical rule may go; safety, credential, money,
  publishing and merge rules stay.
- `build-the-lever`: build a tool when it saves work or makes the result
  checkable, not to show the principle was applied.
- `build` design step: a settled fix answers three steps; the Principles line
  is for a reader, not for a check to parse.
- `arena` and `interrogate`: when every candidate or reviewer agrees, one more
  argues the opposite before the verdict. Arena runs one dissenter per
  comparison, scores it on the rubric, and reframes at most once. `architect`: a past rationale is
  evidence, not a constraint. `reflect`: only a recurring defect goes to lint.
- `build` opens every pull request with each choice made for the user and how
  to reverse it; a correction goes through `correct` (a recurring defect gets a
  guard, a preference a note). `autopilot-full` also keeps a
  `show-me-your-work` decision log.

## 2026-10-21 — four new skills from upstream

- `sharpen` (asks what a top professional would add, their raw material,
  methods and an outside check, then hands back the rewritten prompt without
  doing the task) and `in-your-own-words` (restates the user's goal and
  problem): only when named, as in pstack.
- `create-formal-verification-skill` (verify one high-harm property tests
  rarely reach, show it fail on a broken variant, state bounds, and leave a
  project skill that records the covered code and its sync commit) and
  `maintain-formal-verification-skill` (bring that check back in line after
  the code changed, and tell drift from a bug). Explicit-invocation; ROUTING
  sends a request to prove or model-check a property (a race, an invariant, a
  case tests rarely reach), not an ordinary bug fix, to the first, and an
  existing formal check whose covered code changed since its sync commit to
  the second. create-verification-skill and create-formal-verification-skill link
  to each other.
- Port notes [W6](docs/import-notes/W6.md); dry run and limits:
  [docs/upstream-190d287-new-skills.md](docs/upstream-190d287-new-skills.md).

## 2026-10-21 — a verdict covers the patch, not the revision

- `verify`: step 5 points at a new reference, `references/carry-forward.md`,
  taken from pstack's shipping and autopilot playbooks. The same patch on a
  new base keeps its verdict; if the base changed something the patch uses,
  the change's checks run on the combined result and a pass keeps it. A patch
  changed only in tests, docs or lint configuration keeps each built check's
  result when the build matches apart from noise, and the changed part gets a
  scoped independent review. The patch identity keeps whitespace, so an
  indentation change is never the same patch. One verifier is enough after a conflict
  resolution or small fix. The verifier names the patch it judged, and a
  defect the base already has is not charged to the change unless the change
  copies it or newly reaches it.
- `autopilot-stack`: stack topology has one writer; builders never rebase or
  retarget.
- Why, dry run and limits: [docs/verify-carry-forward.md](docs/verify-carry-forward.md).

## 2026-10-21 — role skills follow upstream's later fixes

- `create-verification-skill`: ready means usable. Launch reaches a usable
  state from empty data, with migrations and seeds done; a journey whose
  prerequisite is missing fails instead of being weakened; a proof on a
  substitute environment lists the setup the real target still lacks. The
  repo interview moved to a reference (pstack `c49b37a`). The follow-up keeps
  its five-question interview and broken-checkout gates explicit at entry.
- `ketchup`: visuals only from what the work already produced, never a drawn
  or fabricated screen; every item of a grouped call keeps its own link,
  impact, evidence and risk, and no count or link replaces an item
  (`ea32d95`, `d00ba6e`, `c86f349`, `afd51cf`, `16541c6`, `bc14437`). Never
  invent a call. An unnecessary, unrequested irreversible step already waiting
  on the user gets one line and no visual.
- `typescript-best-practices`: a brand comes from a validating type guard, not
  a cast; a project's existing opaque-type constructor wins (`0317eb8`).
- `interrogate`: the lead no longer treats more than five findings as a sign
  of weak filtering (`99743e9`).
- Port notes [W5](docs/import-notes/W5.md); dry run and limits:
  [docs/upstream-190d287-role-skills.md](docs/upstream-190d287-role-skills.md).

## 2026-10-21 — four principles restated as reasoning; a readable design note

- `principles`: Attack the Premise, Fix Root Causes, Make Operations
  Idempotent and Test Behavior, Not Implementation take upstream's rewrites
  (pstack `e5136d8`, `36cecbf`): test the premise directly instead of a census;
  a guard is a fix only when the state it handles is legitimate, and a deep dig
  ends with a proposed always-on signal; derive each step from the state that
  exists; judge a test by breaking the behaviour and by changing the internals.
  `correct` step 3 and design steps 7 and 8 follow.
- `build`'s design note ends with one `Principles:` line (names and the choice
  each changed, or `n/a: <reason>`) that a project's checks can read.
  Mainworthy's description check now requires it: 3 of 169 of its pull
  requests since the design step named a principle, though agents read the
  index in nearly every code thread.
- Why, dry run and limits: [docs/upstream-190d287-principles.md](docs/upstream-190d287-principles.md).

## 2026-10-16 — lessons go into code, not into rules files

- `verify`: each real finding is fixed with a check that catches it again.
  To stay under the cap, the verifier's "do not accept the author's output"
  goes (running every check yourself already says it), and two phrases are
  shortened.
- `build`: a correction, or a mistake made before, gets the strongest guard
  `correct` names; an instruction-file rule is only for judgment.
- `ROUTING.md`: `correct` also routes when an agent is about to add a rule to
  AGENTS.md or another agent instruction file. `correct` gains a "One rule"
  section for that case: no repository sweep, one mistake taken down the
  levels, and a rule only if the user asked for it (one row naming its
  guard) or it still needs judgment.
- Why, dry run and limits: [docs/lessons-in-code.md](docs/lessons-in-code.md).

## 2026-10-16 — tdd: a bug fix finds every consumer itself

- `tdd` step 1 now carries the design checks a bug fix needs inline: find
  every consumer with the same fault by what the code does, not its name, and
  list them; name the shape if a type or state changes; delete what the fix
  makes redundant. It points at `build`'s design step only for a fix that
  crosses a function boundary or adds a module. Each independently faulty
  place gets a failing test and the fix (consumers of one faulty
  implementation share one check), and the reply lists the consumers checked.
- Dry run: Claude fixed all three consumers of a race in 7 of 7 runs with the
  change against 3 of 7 without. [docs/tdd-design-checks.md](docs/tdd-design-checks.md).

## 2026-10-16 — a design step before code

- `build` has a design step (`skills/build/references/design.md`), read and
  done before the first edit to production code: read the whole principles
  index, list every consumer, name the data shape and make impossible states
  unrepresentable, subtract, change every consumer with the same fault, think
  through retries, tests and the split of work. Its short note goes into the
  pull request and every brief; a delegated builder reads the index and the
  design step before coding. This is pstack's Feature playbook and
  `poteto-agent`, without the mode.
- `autopilot-full` and `autopilot-stack` do the design step before any code or
  brief for an item. `tdd` reads it, and its fix step now fixes the cause in
  every consumer with the same fault.
- `principles`: each entry states its rule, not only when it applies, so
  reading the index alone gives every rule.
- Dry run and limits: [docs/design-step.md](docs/design-step.md).

## 2026-10-15 — model roles: Gemini column removed

- `docs/model-roles.md` drops the Gemini column and the three-provider panel:
  homelab's `routing.json` routes only Codex and Claude now, since Gemini was
  unreliable in T3 Code. No skill changes: the skills never named a provider.

## 2026-10-14 — smaller catalog, verdicts carry forward, unslop checked

- The 24 explicit-invocation skills have `agents/openai.yaml` with
  `allow_implicit_invocation: false`, so Codex no longer lists them in every
  request; every description is at most 200 characters. Codex's endstack
  catalog falls from about 2,285 to 350 tokens a request, Claude Code's from
  415 to 291. `check-skills.py` enforces both. Evidence in
  [docs/catalog-size.md](docs/catalog-size.md).
- `verify`: a re-review covers what changed since the last verdict and what it
  can affect; a verdict carries forward over an unchanged rebase onto a base
  touching nothing the change uses, or prose no tool or agent reads as
  instructions, once the required
  checks are rerun. `ship` and `autopilot-stack` point at it. Dry run in
  [docs/verify-carry-forward.md](docs/verify-carry-forward.md).
- `unslop` checked: applied while writing it removed every counted pattern
  (0 against 50 hits in 80 runs); in real threads the effect is smaller. It
  stays. [docs/unslop-check.md](docs/unslop-check.md).

## 2026-10-14 — model roles: Gemini column

- `docs/model-roles.md` lists Gemini (Antigravity) beside Codex and Claude:
  homelab's `routing.json` now routes every Gemini role to Gemini 4 Argon
  (low, medium or high by class and profile) and no longer to Flash.

## 2026-10-12 — principle groups and step citations

- `principles`: the index is grouped again under upstream's Core, Architecture,
  Verification, Delegation and Meta (the port had flattened it to alphabetical
  order), and carries upstream's rule to name each principle that shaped a
  decision and the choice it changed, citing only references read this session.
- `build` and `tdd` cite a principle at the step it governs, as upstream's
  feature and bug-fix playbooks did. `build` names `fix-root-causes`,
  `model-the-domain` and `sequence-verifiable-units` (2131 bytes). `tdd` names
  `fix-root-causes`, `test-behavior-not-implementation` and
  `sequence-verifiable-units`, and commits the failing test before the fix.
- Dry run in `docs/principle-citations.md`: replies now name the principle and
  the choice (4 of 4 runs against 0 of 4 without the change), and the bug task reads
  `fix-root-causes` and commits the failing test first. The code the agent
  wrote did not change on either task. A linked principle was not opened until
  the skill said to read it.

## 2026-10-12 — routing index (replaces the dropped always-on router)

- Added `ROUTING.md`: one line per situation naming the skill to open, covering
  all 30 skills (1.9 KB; the pstack router was 19 KB). Homelab copies it into
  the global rules, since only those load every turn, so hidden skills are
  routed without growing the catalog. Prose now routes to `unslop` and docs to
  `technical-writing` inside any delivery skill, without editing the core
  skills' size caps. Added `scripts/check-routing.py` with tests. Merge skills route only on an
  explicit request, and `no-comments`, `tdd` and `architect` keep their own
  trigger limits (independent review found the first draft wider; casual skip no longer covers explaining or reviewing). Dry run and
  limits in `docs/routing.md`.

## 2026-10-11 — verify: re-review inputs; stale pending notes

- `verify`: a re-review covers the whole change through the new head, with the
  earlier findings, never the author's reasons for dismissing them (a hosted
  review noted that "the new range" could mean only the incremental diff). Found in the autopilot-full
  dry run, where the author re-asked with its own conclusion. Dropped the
  "Never verify your own work and call it independent" bullet, which step 3
  already says, to keep the size near 2 KB (2170 bytes).
- README and DISTILL.md no longer say the global rule is pending: homelab's
  short rule plus gate has landed. Still open: verifier launch command in
  `homelab route plan`, and `autopilot-full` direct pushes.

## 2026-10-10 — distribution docs

- Cookbook, README and DISTILL.md now describe installation through
  `homelab sync` from a pinned reviewed revision, with `$name` (Codex) and
  `/name` (Claude Code) entry points. Added docs/distribution-checks.md
  (installer evidence, installed-state checks, what is not checked) and
  docs/upstream-token-review.md (pstack PR #538 is already in our snapshot).

## 2026-10-10 — user-agnostic agent instructions

- Removed the owner's name and account from AGENTS.md. Describe the collection
  generically and reserve default review and merging for the user; delivery
  gates and the approved core skill set are unchanged.

## 2026-10-10 — separate delivery stages

- Added build, babysit, ship, autopilot-stack and autopilot-full alongside
  verify, following Daniel's explicit request after he merged PR #2. Building
  does not start watching; readiness is not merge permission; full autopilot
  requires a bounded queue and explicit landing authority.
- Added the command cookbook with prompts, outputs, stopping points and pstack
  source links. Replaced the combined hand-off/land roadmap; retained upstream
  sources and the superseded design as clearly labeled reference material.
- Changed this repository to review-first delivery. Other repositories, global
  rules and installation are unchanged. Recorded pre-implementation acceptance
  checks in `docs/delivery-checks.md`.
- Recorded paired 16-case Codex/Claude catalog and baseline decisions. Codex's
  baseline would reuse an older verdict if it remained applicable; both catalog
  runs required a fresh verdict, applying unchanged verify policy. These are
  bounded simulations, not installed discovery or causal improvement; Claude's
  baseline already respected that gate.
- Tightened babysit readiness even when no edit was made, kept dependency fixes
  inside the authorized scope, made build's stop explicit, and clarified the
  cookbook's immediate-merge example following independent and hosted review.
- Added an original SVG endstack icon and PNG export, with separate stacked
  bars and a terminal endpoint. The inherited pstack logo is unchanged.

## 2026-10-10 — model roles instead of setup-pstack

- Added `docs/model-roles.md`: pstack's per-role model setup mapped to five role
  classes and three effort profiles, kept in homelab's `routing.json` (landed
  there as `10c6450`, with `homelab route models`). Balanced runs Sonnet 5.5 and
  Sol 6.1 at medium or high; Opus only for the hardest tasks.

## 2026-10-10 — import of the pstack role skills

- Ported 23 role skills and 23 principles (as one `principles` skill) from
  `candidates/` to `skills/` with tool, model and harness names removed; skills
  now total 30. Not imported: make-bot-ui, setup-pstack, poteto-help,
  poteto-mode. Added `scripts/check-skills.py` (with tests) and the rules for
  imported role skills in AGENTS.md. Port notes: `docs/import-notes/`.
- Installing them through homelab still needs its allowlist and pin updated.

## 2026-10-10 — break from upstream pstack

- Daniel decided to stop tracking pstack. Deleted the Cursor-only material
  (`.cursor-plugin/`, `agents/`, `automations/`, `vendor/cursor-team-kit/`, the
  pstack README, `docs/guide/`, the inherited logo). The 52 pstack skills not yet
  imported moved to `candidates/` (indexed, not installed). The pre-cleanup tree
  is the git tag `pstack-snapshot`.
- `skills/` now holds exactly the six distilled skills, so
  `npx skills add <path-or-repo>` lists and installs only those.
- Renamed `assets/endstack-icon.{svg,png}` to `assets/icon.{svg,png}`; T3 Code
  looks for `assets/icon.png` (and `.svg`) as a project icon, and previously
  picked up the inherited `assets/logo.png`.

## 2026-10-10 — pointer-only check and delivery dry runs

- Recorded the pointer-only global rule check (`docs/pointer-only-checks.md`,
  33 run records): a bare pointer fails; a short rule with a skill-independent
  gate passed, reviewed by Codex. Homelab's change is prepared, not landed.
- Recorded real-pull-request dry runs of build, babysit, ship, autopilot-stack
  and autopilot-full (`docs/delivery-dry-runs.md`). No skill text changed.
  Open findings: verifier reachability, autopilot-full direct pushes, a
  verifier re-asked with the author's conclusion.

## 2026-10-10 — current-revision verification gate

- Clarified `verify`: material fixes need fresh checks and an independent
  passing verdict on the current revision. A review limit never permits
  unverified delivery. This corrects the ambiguity exposed by PR #1's merge.
- Recorded paired Codex and Claude decision dry runs in
  `docs/verify-gate-checks.md`, including successful no-skill baselines and
  limits. Updated the README's stale day-zero status and kept installation
  and global-rule migration explicitly pending.
- Required passing safety evidence, a fresh verdict after any revision change,
  and reporting of unverified work and non-blocking limits. Extended controls
  against the old text also passed; no causal improvement is claimed.
- Recorded `hand-off` source analysis and planned checks without adding a new
  skill: the twice-recurring-failure condition is not yet established.

## 2026-10-10 — verify

- Added `skills/verify/` (distilled from principle-prove-it-works,
  interrogate, blast-radius). Upstream files kept until DISTILL.md step 5. Dry run recorded in DISTILL.md.

## 2026-10-10 — repository created

- pstack copied from `cursor/plugins@978ca6e` with the history of its folder
  (`git subtree split`), plus the three `cursor-team-kit` skills it links to
  under `vendor/`. Upstream README moved to `docs/pstack-readme.md`.
- Added README.md, AGENTS.md, DISTILL.md. Nothing distilled yet.
