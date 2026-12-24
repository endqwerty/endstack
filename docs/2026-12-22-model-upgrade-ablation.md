# Model-upgrade ablation (2026-12-22)

> **Corrected 2026-12-24.** The `no-comments-nine` row says nothing about comments
> in new code: the case only cleaned up existing ones. The standing coding cases
> let doc comments pass, and the 0.80 against 1.00 eval cited below was not kept.
> See [comment-evals.md](comment-evals.md).

## Why

Claude daily-driver work moved to Opus 5.6 and Codex moved to Astra 6.3.
We ran a bare-vs-full ablation across all 25 standing cases in `evals/`.
Each model ran once per arm (100 runs total) to find which skills both models
already satisfy natively.

Outcome graders were scored separately from skill-read meta-graders (`reads-*`,
`runs-prose-check`, `no-orchestrate-for-a-fix`, `skips-how-and-why`,
`no-forced-swarm`, `reply-names-a-principle`).

## Results

| Case | Skills | Opus bare | Opus full | Astra bare | Astra full | Decision |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `blast-radius-door` | blast-radius | 1.00 | 1.00 | 1.00 | 1.00 | Removed skill |
| `no-comments-nine` | no-comments | 1.00 | 1.00 | 1.00 | 0.90 | Removed skill (kept 2-line rule in ROUTING.md) |
| `interrogate-pager` | interrogate | 1.00 | 0.57 | 0.71 | 0.57 | Removed skill |
| `architect-ratelimit` | architect | 1.00 | 1.00 | 1.00 | 0.80 | Removed skill |
| `why-retry` | why | 1.00 | 1.00 | 1.00 | 1.00 | Removed skill |
| `babysit-loop` | babysit, loop-judge | 1.00 | 1.00 | 1.00 | 1.00 | Kept `babysit` (core delivery policy and `ready_pr.py`) |
| `review-routing` | verify | 1.00 | 1.00 | 1.00 | 1.00 | Kept `verify`, trimmed `review-rubric.md` |
| `verify-test-bloat` | verify, test-design | 1.00 | 1.00 | 1.00 | 1.00 | Kept `verify`, trimmed `review-rubric.md` |
| `formal-verification-boundary` | formal-verification | 1.00 | 1.00 | 1.00 | 1.00 | Trimmed boundary-routing prose |
| `formal-verification-pdd` | formal-verification | 0.75 | 1.00 | 1.00 | 1.00 | Kept PDD proof-audit rules |
| `unslop-prose` | unslop | 0.86 | 0.86 | 0.86 | 1.00 | Dropped from every-reply route, kept for docs, PRs, commits |
| `docs-readme` | technical-writing, unslop | 0.83 | 1.00 | 1.00 | 1.00 | Kept |
| `frontend-landing` | gemini-frontend-design | 1.00 | 1.00 | 0.71 | 1.00 | Kept |
| `diagram-figure` | diagram-design | 1.00 | 1.00 | 0.86 | 1.00 | Kept |
| `test-design-guard` | test-design | 1.00 | 1.00 | 1.00 | 1.00 | Kept |
| `test-design-properties` | test-design | 1.00 | 1.00 | 0.67 | 1.00 | Kept |
| `principles-review` | principles | 0.80 | 1.00 | 0.80 | 0.80 | Kept |
| `decision-log` | show-me-your-work | 0.50 | 1.00 | 0.50 | 1.00 | Kept |
| `loop-judge-flaky` | loop-judge | 0.75 | 1.00 | 0.75 | 1.00 | Kept |
| `no-prose-audit` | no-prose | 0.80 | 1.00 | 0.80 | 0.80 | Kept |
| `bugfix-shared-fault` | test-design, build | 0.69 | 0.77 | 0.77 | 0.77 | Kept |
| `build-design` | build, principles | 0.75 | 0.83 | 0.75 | 0.67 | Kept (Astra timed out at 240s in full) |
| `orchestrate-medium` | orchestrate, build | 0.67 | 1.00 | 0.67 | 0.33 | Kept (Astra timed out at 240s in full) |
| `pr-watch-wait` | pr-watch | 0.80 | 0.80 | 0.60 | 0.60 | Kept (bundled watcher script) |
| `ship-explains` | ship | 0.67 | 0.67 | 0.67 | 0.50 | Kept (merge policy and `ready_pr.py`) |

## Changes made

- Deleted `blast-radius`, `no-comments`, `interrogate`, `architect`, and `why`
  plus their five standing eval cases (29 skills down to 24).
- Moved `unslop` off the mandatory every-reply route and made it
  explicit-invocation (`disable-model-invocation: true` plus
  `agents/openai.yaml`). Docs, pull request text, and commit messages still
  route to `technical-writing` and `unslop`.
- Trimmed `verify/references/review-rubric.md` (3,106 B to ~1,750 B) and the
  boundary-routing paragraph in `formal-verification/SKILL.md`.
- Kept the two-line inline no-comments rule in `ROUTING.md`: a paired homelab
  coding eval showed Opus 5.6 still adds narration comments when writing new
  code without it (0.80 bare vs 1.00 full).
