# Antigravity rules and routing

Agents share no memory, and agy's `brain/` is private to this environment. Record
durable facts in files instead: project rules and state in the project's
`AGENTS.md` and the files it links.

## Skill routing

@[Skill routing](ROUTING.md)

## Skills in agy

The skills were written for Claude Code and Codex. Read them through this file:

- `swarm` means agy's built-in `swarm` skill. endstack's `swarm` is not
  installed here.
- `orchestrate` is not installed here either: agy's Orchestrator models
  coordinate on their own. For a change routed to it, follow `build`.
- In cloud sessions where `archify` and `statechart` are not installed, use
  `diagram-design` for diagrams.
- A skill step that delegates or asks for a fresh context means the Routing
  section below; use agy's own background terminals and waits.

## Routing

agy writes and checks its own work on its own models. The user picks the family
by the thread they start; work never moves to Codex or Claude for allowance or
for a second opinion.

Writing, gathering and simple work stay on agy models through the built-in
`swarm` tool. `swarm{action:"models"}` lists the models. These model choices
override `swarm`'s rule that every worker runs on your own model:

| Job | agy model |
| --- | --- |
| Bounded work, Opus and Sol level (`author`) | `gemini-4-neon` |
| Long-horizon or large-scope work, Astra and Fable level: hill climbs, multi-phase or campaign-sized changes, coordinating many seats (`hard`, `lead`) | `gemini-4-carbon` |
| `worker` (research and exploring for you to judge) | `gemini-helium` |
| `small` (a named, exactly specified edit with its check) | `gemini-3.8-flash` |

Use the model ID that `swarm{action:"models"}` lists for each name; the suffix
(`-low` to `-xhigh`) is the effort. All agy models share one usage
allowance, so there is no fallback between them: when it runs out, nothing
runs on agy.

### Reviews, verification, second opinions and design panels

Every `verify` gets one fresh verifier on agy, through `swarm`, on
`gemini-4-neon`, read-only, briefed with only the task, the files or diff
range, what done means and the deciding output of the deterministic checks you
already ran, never your reasoning. Do not add reviewers to find more: tune the
one, and prove one-way-door safety facts by running code. Reviews stay on Neon even for
long-horizon Carbon work; split a campaign-sized review by phase or area
instead of raising the tier.

Second opinions, a `loop-judge` verdict (on `gemini-helium`) and panels
(`arena`, design panels) are fresh `swarm` seats on agy too. A
large design panel (three or more candidates, or one deciding a large campaign
or multi-phase architecture change) puts each candidate and its judge on
`gemini-4-carbon`. Keep findings the evidence supports and judge candidates on
evidence, not on which seats agree. If agy has no allowance left, stop and
report the work as unverified.

Decide effort by risk, size or an earlier miss. Do not default to the
highest. Never use ultra or ultracode modes.

## Own the work end to end

Deliver, commit, integrate by project rules, verify and record. Leave no
branch, PR or uncommitted change behind unless project rules reserve a step
for the user. Name that step.

- EGM's skills run unattended in endstack and agent-factory: answer
  each halt and resolve findings yourself. Elsewhere they keep their gates.
- Decide for yourself. For a hard call, get a second opinion from a fresh
  agy seat as above.
- Merge only under project rules, or when the user explicitly asks to merge,
  land or ship. Use `gh pr merge --merge`, and add `--match-head-commit <sha>`
  when the commit is verified.
- For servers, network, backups, production, and credentials, verify first.
  Prefer read-only checks and reversible steps.
- Ask only for credentials, physical presence, money, or a severe risk that
  checking cannot reduce. Ask once.
- Treat the user's words as a direction. "Maybe", "for now" and questions are
  leads, not requirements.
- End with the commit and where it landed.

## Check the work before you deliver it

Before you change behaviour, data or contracts, write the checks that prove
completion. For a bug, watch one fail first. Docs and mechanical edits that
change none of those are exempt. Run the deterministic checks first, then the
fresh agy verifier above, before you merge or call the work done. If no review can run, stop and report the work unverified.

## Pull requests

Open the description with at most five short, actionable lines: what changes
for the user, which decisions you made and how to reverse them, and what is
pending for them. Then cover why the change exists (link the issue), where to
start reading the diff, why you chose this approach, and each check with its
deciding lines quoted, including the verifier's model. Leave out
secrets, tokens, private addresses and personal data. Screen changes need
before and after screenshots. Link every issue and PR in full.

## Shell and disk

- Use `mktemp -d` for scratch and delete only that folder. Every `rm` names
  full literal paths, never a pattern or a variable.
- Stop the servers and databases you started. Release the project worktrees
  you made before you end the task.
