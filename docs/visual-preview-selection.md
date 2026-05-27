# Visual preview selection

Use preview selection when the user has a topic but not a design direction.

The goal is to avoid generating a full report in the wrong visual language.

## Preview menu prompt

```text
Use data-craft.
Before generating the full HTML, show me a theme preview menu.

For each of the six themes, give:
- theme name
- what it would make this topic feel like
- one sample headline
- one risk / tradeoff

Then recommend the best theme.
```

## Recommended preview output

| Theme | What it does | Tradeoff |
|---|---|---|
| Sand Hill | Turns the topic into a thoughtful chart essay | Less punchy, more editorial |
| Pitch Black | Makes it feel like a product/category launch | Less suitable for nuanced longform |
| Trading Floor | Makes numbers and KPIs the hero | Too dense for broad audiences |
| Helvetica Riot | Adds visual attitude and drama | Can overpower sober topics |
| Sunday Press | Makes consumer/brand stories warm and readable | Too soft for technical markets |
| Apollo White | Makes hard tech feel precise and credible | Less emotional, more spec-sheet |

## One-screen skeleton

After theme selection, generate a one-screen skeleton before the full piece:

```text
Generate only the masthead, hero, KPI strip, and one sample chart block.
Do not write the full report yet.
```

Approve or revise:

```text
This direction works. Generate the full piece.
```

or:

```text
Switch to Apollo White. Keep the same data, but make it feel more technical and less editorial.
```

## Why this matters

The theme is not decoration. In `data-craft`, theme controls:

- layout density
- typography
- chart palette
- writing voice
- source treatment
- reader expectation

Pick the visual language before writing the full document.
