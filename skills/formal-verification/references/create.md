# Create a verify skill

Write the verify skill for an agent who reads it cold, mid-change, and has never seen your work. Apply the target, tool and quality rules in [the skill](../SKILL.md) first.

### Generate the verify skill

Write a project-local skill with frontmatter that names the area and says when to use it. Without frontmatter, the skill never registers. From the skill alone, the next agent must be able to tell whether a change touches the verified code, run the check, tell a real bug from a modeling error, and update the verification when a change is intended. Put the coverage record and the sync commit in the skill, and tell the next agent to move the sync commit forward only after it confirms that the verification describes the code at the new commit. Use this repo's real commands, paths, and nouns, and leave no placeholders.

Ship a deterministic trust-gate check run by the same entry command. Have it scan verification files and fail on any unapproved escape hatch (`admit`, `sorry`, `assume(false)`, or an `assume`, `axiom`, or external-body wrapper without an inline `TRUSTED:` justification). For each external boundary in that trust ledger, add or name the runtime check via [test-design](../../test-design/SKILL.md) that exercises the real boundary against the assumed contract.

Wire the proof and trust-gate command into the project's standard check suite when it runs fast enough for every change. When the full prover runs on a code-change or periodic schedule instead, wire a fast covered-file drift check into the standard check suite that fails when covered files change past the recorded sync commit without re-verifying. Exclude auxiliary models and replay harnesses from packaged release outputs.

If the check is a TLA+ model, tell the next agent to read every result with the `statechart` skill. It shows each invariant violation the checker finds as its shortest path in plain words, and when the check passes it draws how the system moves between states. Refer to `statechart` by name. Its commands, options and file paths change between releases and machines, so copy none of them into the generated skill or its scripts.

### Prove it before you hand off

1. **Non-vacuity and per-clause mutation.** Confirm guarded paths and preconditions are reachable by seeing a planted false assertion fail. Then plant one scratch code mutant for each postcondition or invariant clause and confirm the check rejects every mutant. Tighten or drop any clause whose mutant still passes.
2. **Spec-versus-intent attack.** Give one fresh read-only adversary on your own provider only the plain-language intent, the formal specification, and the trust ledger, with no author reasoning. Ask it to construct an input or compliant implementation that satisfies the formal specification while breaking the intent. Tighten the specification and re-prove until no loophole survives. If the harness has no separate worker, run this adversarial pass yourself and state that it was not independent.
3. **Cold run of the local skill.** Follow the generated skill once, as the next agent would, on a scratch change that breaks the property in the real code. It must catch the break. Then drop all scratch changes and confirm that the check and trust gate are back where they started: passing, or failing only on the findings you will report. A verify skill that was never run is a draft. If the skill misses the break or a step does not run, fix the skill or the verification, not the scratch change.

### Hand off

Tell the user what you verified, which tool you used and why, the bounds, the trust ledger and runtime boundary checks, the per-clause mutation and spec-attack results, what the check found in plain words, how to run it, how it is wired into standard checks, and what it does not cover. Suggest a second target only if you found a close one. Point the user at this skill's maintain pass for bringing the verification back in line after changes that did not recheck it.
