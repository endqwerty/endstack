# Maintain the verification

Maintain a verify skill that [the create part](create.md) generated, or any project-local skill running a model checker, prover, or code-level verifier against named code. The project-local skill handles changes made while using it; this pass handles skipped checks. Give each check one outcome from [the skill](../SKILL.md), and keep to its edit scope.

### Pass

1. **Find the checks.** Find verify skills by function, not name: project skills running a model checker, a prover, or another verifier against named code. Read each, or the one the user named. For each check, collect the property, the code it covers, the bounds and assumptions, the command that runs it, and the commit where it was last confirmed to describe the code. If no verify skill exists, stop and use [the create part](create.md). If the skill does not record a sync commit, use the last commit that changed the verification files, and say that you did.

2. **Run it as it is.** Run each check and its trust gate once before you change anything, and record the results. A pass here does not tell you that the code is correct. It tells you that the old description still holds. A failure here can be drift, an unjustified escape hatch, or a bug. Do not decide which until step 5.

3. **Read every change to covered code.** Diff the covered files from the sync commit to the current commit, and read each commit message. Also inspect any new or changed `TRUSTED:` assumptions, bounds, or solver escape hatches in the verification files. Also look for code that moved: a covered function that is renamed, split, or moved to another file is still covered code. Also look for new code that touches the state that a check guards, such as a new function that writes the same fields. For each change, decide which of these it is:
   - **No effect.** The change does not alter anything the verification describes, such as formatting, comments, or code paths that the verification does not cover. Check this against the model or harness, not against the commit message.
   - **The verification no longer describes the code.** A step that was one indivisible action is now two, a branch was added or removed, a check moved, a new path reaches the guarded state, or a value now has a different range. The model or harness must change.
   - **The promise changed on purpose.** The change alters what the code promises, and evidence in the change says that this is intended: the doc comment, the tests, the changelog, or the commit message. The property must change, and you must cite that evidence.
   - **The promise may be broken.** The code changed, and no evidence says that the promise changed. Treat a failure that follows as a bug candidate.

4. **Update from the code, not from the result.** Change the model or harness so that each changed part again points to code that a reviewer can open, and keep one indivisible step in the code as one step in the verification. Write the update from the code before you rerun, and do not shape it by what makes the check pass. Change a property only for a promise that changed on purpose. Write down the old wording, the new wording, and the evidence. Keep the bounds unless the change makes them wrong. If you must reduce a bound, say so in the report.

5. **Rerun and judge each result.**
   - **Pass:** the check can now pass on a description that has lost the ability to fail. Confirm the trust gate passes with no unjustified escape hatches, confirm guarded paths remain reachable, and plant a scratch code mutant for each touched or added postcondition or invariant clause to confirm the check rejects it. Drop all scratch breaks. Whenever a promise or specification clause changed, run one fresh read-only spec-versus-intent attack on your own provider (passing only the plain-language intent, the formal specification, and the trust ledger) to rule out spec loopholes.
   - **Fail:** replay the counterexample against the real code, step by step. If a step cannot happen in the code, the verification is wrong. Fix the verification, and say what was wrong. If every step can happen, it is a bug. Name the commit that introduced it, tell the counterexample as a sequence of steps in the code's own words, and state the harm in one sentence. If a cheap test or reproduction against the real code shows the bug, add it to the report as evidence. Do not commit it to the product code.

6. **Update the verify skill.** Update the code that each check covers, the commands, the bounds, the trust ledger and runtime boundary checks, and the sync commit. Set the sync commit to the commit that you checked, and confirm the standard check suite or sync-commit drift check points to it. Do not move the sync commit for a blocked check, and say so in the report. Then follow the verify skill once as the next agent would, so that you know its steps still run.

### Report

Open [the report requirements](report.md) now and use them for the hand-off.
