---
name: empirical-research
description: Research a new ask, feature or idea against the project's design principles, project goals and skills, checked empirically before building.
disable-model-invocation: true
---

# Empirical research

Evaluate a new ask, feature or technical idea against this project's principles, goals and real evidence before designing or writing production code.

Keep the repository clean: do not edit tracked files during research. Run probes in a temporary scratch directory and remove it when done.

## 1. Load the project's yardsticks

Read the repository's local `design-principles` and `project-goals` (in `.agents/skills/`, `docs/`, or wherever the repository keeps them), along with any skills relevant to the ask.

- If either `design-principles` or `project-goals` is missing, fall back to the repository's instruction files and docs, mark inferred constraints as inferred, and name the missing file in your reply.

## 2. Check fit before designing

Map the ask against both yardsticks:

- **Principles:** list each principle the ask serves and each it strains or violates. If it conflicts with a confirmed principle, surface the conflict directly instead of inventing a workaround.
- **Goals and invariants:** name the overall project goal and each affected subsystem target or invariant. State whether the ask moves a target, protects an invariant, or adds cost with no measured lift.

## 3. Check the deciding assumption empirically

Find the one or two assumptions that would flip your recommendation if wrong, and test them against reality instead of arguing from opinion:

- Read the actual code, config, logs or data involved.
- Run the subsystem's baseline measurement script if one exists.
- When code inspection and existing baselines cannot settle the question, run the smallest throwaway probe or benchmark in a temporary scratch directory to measure the real behavior or bottleneck. Follow [benchmark-checklist](../benchmark-checklist/SKILL.md) for any performance number you report.

Never extrapolate a bottleneck, failure mode or user impact you could measure in seconds.

## 4. Report the verdict

Lead with a clear recommendation: **build**, **shape differently**, **skip**, or **needs human call**.

Include:

- **Principle and goal fit:** which principles and subsystem targets support or block the ask, with exact names.
- **Empirical evidence:** the commands run and the deciding numbers or observations (or what could not be measured and why).
- **Recommended path:** if shaping differently, the concrete alternative that satisfies the principles and goals.
- **Yardstick gaps (optional):** at most two proposed additions or edits to `design-principles` or `project-goals` if this research exposed a missing principle or unmeasured subsystem. Wait for approval before editing either file.
