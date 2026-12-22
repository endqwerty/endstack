# diagram-design plugin

## Why (2026-12-21)

Daniel asked to add
[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
(MIT). It is one skill that draws static diagrams as HTML with inline SVG, in 54
types, and redraws draw.io, Mermaid, Excalidraw and PlantUML files. It is pinned
as a plugin, like EGM and DemoLab, not ported: its `SKILL.md` is 39.5 KB against
the 6,000-byte limit for `skills/`, with 610 KB of scripts behind it.

## Which diagram skill

| Need | Skill |
| --- | --- |
| States from a checked model, or a bug as a path | `statechart` |
| Explorable, or backed by evidence from the code | `archify` |
| Anything else: a figure for a doc, slide or post, a chart, a redraw | `diagram-design` |

A plain picture of states used to go to `archify`; it now goes to
`diagram-design`.

## Review of the pin

Read at `70eafe3` (version 2.6.279):

- No install hooks, no telemetry and no MCP server that starts on its own.
  `mcp_server.py` ships but no manifest registers it.
- `report_issue.py` drafts an issue for upstream's public tracker. It sends
  nothing without `--submit` or `--check-duplicates`, and the skill asks for
  approval before either.
- Its pages load Google Fonts when opened, the PNG and PDF exporters included,
  unless the style guide says to use system fonts. Taking a style from a
  website fetches that site, only when the user picks that option.
- On first use in a project it asks which style to use, and it states a plan
  before drawing. An unattended run takes the default style and says so.
- A style loaded without a project marker is written into the installed copy.
  The next pin replaces that copy, and on Antigravity the next `homelab sync`
  does, because sync compares its files with what it installed. Choose a style
  with a `.diagram-design` marker in the project instead; the profile then lives
  in `~/.diagram-design/`.

Upstream releases several times a day and has no tags to pin to, so move the pin
only for a fix or a type you need.

## Costs

- The description is 1,002 characters, five times the limit for `skills/`, and
  every harness lists it on each request: about 280 tokens. Claude Code also
  lists seven commands, and Antigravity turns those into seven more skills.
  Hiding them needs a fork.
- Installed size is 37 to 61 MB per harness, plus a 61 MB source checkout.
  Most of it is upstream's gallery.

## Checks

- homelab's own plugin installer, run against a scratch home, put the pin into
  Claude Code, Codex and Antigravity; all three reported `ok`.
- `diagram-figure`, one run per arm, `main` against `f43472b`:

| Agent | main | head | What changed |
|---|---|---|---|
| Claude | 0.88 | 1.00 | read the skill; main already met every output check |
| Codex | 0.50 | 1.00 | read the skill; main laid the figure out in HTML and CSS, with shadows, not as one scalable SVG |

- Over-triggering: `frontend-landing` at `f43472b` scored 1.00 on both agents,
  and neither opened diagram-design.
- Claude's two figures, rendered side by side, were both correct and readable,
  each with a legend and the main point marked. They differ in style.

The scores show that the route and the install work. One run per arm does not
show that figures are better in general. On `main` both agents looked for
`archify`, which the eval does not install, so those arms drew with no diagram
skill. `f43472b` said "app UI" where the merged route says "web app UI", as
`main` does. Antigravity was not run through the eval, and choosing between `archify` and `diagram-design` was not tested.

To reverse: delete the `diagram-design` entry from `plugins.json`, restore the
diagram line in `ROUTING.md`, then move homelab's endstack pin; sync uninstalls
the plugin.
