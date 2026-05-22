# Prompting guide

How to get the format and display you want from `data-craft`.

## The minimum useful prompt

```
Build me a [theme] [format] on [topic].
```

Example:
```
Build me a Sand Hill chart-essay on the state of GPU pricing.
```

Claude will pick the layout, generate the HTML, and save it as a self-contained file.

## Specifying the theme

The four themes are deliberately distinct. Pick by the feel you want:

| Want it to feel like... | Use |
|---|---|
| A magazine essay | **Sand Hill** |
| A product launch page | **Pitch Black** |
| A Bloomberg terminal | **Trading Floor** |
| A Bauhaus broadsheet | **Helvetica Riot** |

Theme names are case-insensitive. You can also let Claude pick by describing the audience or vibe ("make it feel like a Vercel launch" → Pitch Black).

## Iterating

`data-craft` is built to take iteration well. Ask for the specific change:

```
Make the hero headline bigger.
Switch the accent to a warmer red.
Add a callout block before the final section.
Make the KPI strip 2 rows instead of 1.
```

Don't redo the whole thing — just ask for what's different.

## Mixing themes across a project

A single project can use different themes for different surfaces. Sand Hill for the main report. Trading Floor for the data appendix. Pitch Black for an executive summary. Each theme has its own job; use them deliberately.

What *doesn't* work is mixing inside one piece. Don't ask for "Sand Hill but with Trading Floor density." Pick one. If you need a hybrid, the answer is usually a new theme — which you can request or contribute.

## When the layout is wrong

- **Density too low?** Ask for more tiles per row, smaller padding, denser tables.
- **Density too high?** Ask for whitespace, larger headings, fewer tiles.
- **Wrong tone?** Reference the theme card: *"This sounds too neutral for Pitch Black. Make it more declarative."*
- **Chart label overlap?** Ask Claude to render-test: *"Generate this and screenshot it. Check that no labels overlap."*
