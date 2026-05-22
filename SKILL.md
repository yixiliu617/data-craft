# data-craft

> Beautiful, themed data displays. Four visual idioms with matched voices, rendered as self-contained HTML.

**Status: SKILL.md content in development. The full skill instructions ship in v1.0.**

This file is the entry point for Claude when this skill is invoked. The full version will include:

1. **Theme selection logic** — when to pick Sand Hill, Pitch Black, Trading Floor, or Helvetica Riot
2. **Voice profiles per theme** — sentence rhythm, signature moves, what tone to commit to
3. **Layout patterns per theme** — what tiles, what density, what colors, what grids
4. **Data verification rules** — see [`docs/methodology.md`](docs/methodology.md) for the citation rules the skill enforces
5. **Common pitfalls** — TAM hallucinations, stale GitHub stars, the difference between "closed" and "in talks" rounds
6. **Examples** — references to the four golden HTML files in `examples/`

In the meantime, you can use this project as a reference. The four example HTML files demonstrate what the output should look like; the four theme cards in `themes/` describe each visual idiom in detail.

## For now: how to use this repo

1. Browse the [README](README.md) for the project pitch and gallery
2. Read the four theme cards in [`themes/`](themes/) to understand the visual languages
3. Open the four examples in [`examples/`](examples/) in a browser to see them rendered
4. Read [`docs/methodology.md`](docs/methodology.md) for citation rules
5. Read [`docs/prompting-guide.md`](docs/prompting-guide.md) for prompt patterns

Once SKILL.md is complete, dropping this folder into `~/.claude/skills/data-craft/` will activate the full skill — Claude will produce data-craft-quality output whenever you ask for a chart, dashboard, report, or briefing.
