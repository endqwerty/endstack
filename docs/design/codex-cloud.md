# Codex Cloud setup

Run the [setup command](../../README.md) as the Codex user from the workspace
root. The checkout must remain at the same path. Only use a trusted checkout
because edits to linked skills take effect on the next load.

## Behaviour

- On a clean workspace, link each installable skill into the skills directory
  under CODEX_HOME (default ~/.codex). Create a workspace AGENTS.md pointing to
  the checkout’s routing index. Running again restores missing links.
  Check with CloudSetup.test_install_and_retry.
- Keep an existing AGENTS.md. Add a reference to /workspace/endstack/ROUTING.md
  manually if needed. A conflicting skill stops setup. Resolve the conflict
  and rerun. Check with CloudSetup.test_preserve_existing_files.

Links avoid stale copies. Rerun after adding skills. Remove obsolete links
manually after renames or removals, since setup never deletes user files.
To undo setup, remove the setup command, the links targeting this checkout
and the generated routing instruction.
