# Port note: `no-prose`

- Source: `cursor/plugins@aa9d1df` (`pstack/skills/no-prose/SKILL.md`).
- Kept the four-step structure (inventory and classify, enforce first and delete dead prose, blinded ablation eval, report and prune) and its operational guardrail rule.
- Removed harness, tool, and cross-vendor coupling:
  - Replaced `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, `.cursor/skills/**` with generic root instruction, rule, and skill phrasing.
  - Replaced `principle-encode-lessons-in-structure` with links to `principles` and `test-design`.
  - Replaced `poteto-mode/playbooks/eval.md` with direct blinded-grading phrasing and replaced the cross-vendor judge requirement with a fresh judge on the author's own provider, matching `endstack`'s review policy.
  - Replaced `git history` and `commit SHAs` with `version history` and `revision IDs`.
- Added `agents/openai.yaml` (`allow_implicit_invocation: false`), routed it in `ROUTING.md`, and added standing eval `evals/no-prose-audit/`.
