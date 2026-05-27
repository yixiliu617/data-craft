# Prompting guide

How to get the format and display you want from `data-craft`.

## The minimum useful prompt

```text
Build me a [theme] [format] on [topic].
```

Example:

```text
Build me a Sand Hill chart essay on the state of GPU pricing.
```

The agent will pick the layout, generate the HTML, and save it as a self-contained file.

## Specifying the theme

The six themes are deliberately distinct. Pick by the feel you want:

| Want it to feel like... | Use |
|---|---|
| A magazine essay | **Sand Hill** |
| A product launch page | **Pitch Black** |
| A Bloomberg terminal | **Trading Floor** |
| A Bauhaus broadsheet | **Helvetica Riot** |
| A warm consumer editorial | **Sunday Press** |
| A hard-tech press kit | **Apollo White** |

Theme names are case-insensitive. You can also let the agent pick by describing the audience or vibe.

Example:

```text
Make it feel like a Vercel launch page.
```

This usually maps to Pitch Black.

## Preview before generating

If you are not sure which theme fits, ask for a preview menu first:

```text
Before generating the full HTML, show me all six data-craft theme options.
For each theme, include one sample headline and one tradeoff.
Then recommend the best theme.
```

For important pieces, ask for a one-screen skeleton before the full report:

```text
Generate only the masthead, hero, KPI strip, and one sample chart block.
Do not write the full report yet.
```

## Iterating

`data-craft` is built to take iteration well. Ask for the specific change:

```text
Make the hero headline bigger.
Switch the accent to a warmer red.
Add a callout block before the final section.
Make the KPI strip 2 rows instead of 1.
```

Do not redo the whole thing. Ask for what is different.

## Mixing themes across a project

A single project can use different themes for different surfaces. Sand Hill for the main report. Trading Floor for the data appendix. Pitch Black for an executive summary.

What does not work is mixing inside one piece. Do not ask for "Sand Hill but with Trading Floor density." Pick one. If you need a hybrid, the answer is usually a new theme.

## When the layout is wrong

- **Density too low?** Ask for more tiles per row, smaller padding, denser tables.
- **Density too high?** Ask for whitespace, larger headings, fewer tiles.
- **Wrong tone?** Reference the theme card: "This sounds too neutral for Pitch Black. Make it more declarative."
- **Chart label overlap?** Ask the agent to render-test: "Generate this and screenshot it. Check that no labels overlap."
