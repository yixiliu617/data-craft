# Contributing

Thanks for the interest. `data-craft` is a small project, and contributions are welcome — especially new themes.

## What we want

- **New themes.** Each one should be a complete visual idiom, not a recolor of an existing one. Strong opinion about the audience, voice, and use case. Ship with a golden example.
- **Better citation patterns.** If you've found a way to verify a class of data we currently estimate, open an issue or PR.
- **Fixes to the existing four themes.** Visual bugs, accessibility improvements, mobile layout issues.
- **Documentation.** Better prompting examples, edge cases, theme-mixing tips.

## What we don't want

- Themes that compete with existing ones on the same axis (we don't need a second "dark dashboard")
- Themes that are recolors without a distinct voice profile
- Charts/components that require external dependencies beyond ECharts and Google Fonts
- Single-PR rewrites of the project structure

## Adding a theme

1. Read the four existing theme cards in `themes/` to understand the structure.
2. Pick a clear aesthetic genealogy. Theme cards reference Bauhaus, Bloomberg Terminal, Stratechery, Vercel. What's yours?
3. Build a golden example HTML file in `examples/` using real, current data. The example is what proves the theme works.
4. Write a theme card in `themes/your-theme-name.md` following the existing structure (design tokens table, voice profile, layout patterns).
5. Add a row to the gallery in `README.md`.
6. Update `SKILL.md` so Claude knows when to use it.
7. Open a PR with screenshots.

## Citation accuracy

All examples in this repo are expected to follow the citation rules in [`docs/methodology.md`](docs/methodology.md). PRs with un-sourced numbers or "lorem ipsum" data will be asked to either source the figures or use clearly labeled placeholder data.

## Tone

`data-craft` outputs are editorial. Themes have voices. PRs that just copy our example prose without adapting voice to theme will be asked to revise.

## Code style

- HTML/CSS/JS only. No build step.
- CSS variables in `:root`, prefixed with theme initials (`--sh-`, `--pb-`, `--tf-`, `--hr-`).
- Inline `<script>` with ECharts via CDN.
- Self-contained: open in browser, it works.
- File size budget: under 100 KB per HTML file is the soft target.

## Reporting bugs

Open an issue with:
- Browser (Chrome/Safari/Firefox + version)
- Which theme + which example file
- Screenshot of the bug
- What you expected vs. what you saw

## License

By contributing, you agree your contributions will be MIT-licensed alongside the rest of the project.
