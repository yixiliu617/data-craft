# Apollo White

> The aerospace press-kit aesthetic. Pale blue-grey paper, Inter sans, electric blue accent. Like a SpaceX launch announcement or a NASA mission report.

## When to use

- Aerospace, defense, hard-tech reports
- Engineering briefings, technical specifications
- IPO previews and pre-listing investor briefings for hard-tech companies
- Scientific R&D communication
- Anything that should feel like a credible, technical, professional document — but bright and forward-looking, not dim or somber

## When NOT to use

- Financial / equity tearsheets (use Trading Floor — its dense terminal aesthetic fits better)
- Consumer brand or lifestyle content (use Sunday Press)
- Magazine essays (use Sand Hill)
- Anything where the audience needs warmth or personality

## Design tokens

| Token | Value | Notes |
|---|---|---|
| `--aw-paper` | `#f7f9fc` | pale blue-grey, the press-kit background |
| `--aw-paper-2` | `#eef2f7` | card backgrounds |
| `--aw-card` | `#ffffff` | tile interiors |
| `--aw-ink` | `#0a1628` | deep space ink with blue undertone |
| `--aw-ink-soft` | `#3a4358` | body text |
| `--aw-ink-muted` | `#6a7388` | tertiary |
| `--aw-line` | `#dde3ec` | quiet dividers |
| `--aw-blue` | `#0052ff` | electric blue — primary accent |
| `--aw-sky` | `#5891f8` | secondary blue |
| `--aw-steel` | `#2e3b52` | deep structural color for tiles |
| `--aw-signal` | `#dc2626` | warning/alert red, used very sparingly |
| `--aw-sans` | Inter | everything |
| `--aw-mono` | JetBrains Mono | data labels, kickers, axis |

## Voice profile

**Tone:** Precise, technical, spec-sheet feel. Aerospace press-kit. The engineers don't need to shout — the facts speak for themselves.

**Sentence rhythm:** Tight, declarative, professional. "Per [source]" attribution inline. Numbers are the headline; prose is connective tissue.

**Signature moves:**
- Inter 700 hero at 88-104px, with one accent-blue word
- "// kicker" markers in mono caps for section labels
- "Status: [TAG]" indicator with bullet dot in masthead — feels like a launch board
- Aerospace-style callout boxes with blue left rule and "// CONTEXT" label
- Crosshair geometric brand mark in electric blue (square with cross)

**Example opening:**
> A trillion-dollar private rocket company goes *public.*

The "*public*" is in electric blue. No italics — the emphasis is purely chromatic.

## Layout patterns

- Subtle drafting-paper grid overlay via CSS gradient (80px squares, 2.5% opacity)
- KPI strip near hero: 4 spec cells in a single horizontal row, divided by hairline borders
- Tiles use `border-radius: 6-10px` (rounded but less so than Sunday Press)
- Tags carry meaning: `blue=key/core`, `ghost=neutral`, `steel=technical`, `signal=warning/unverified`
- Tables use the "spec sheet" formula: bold metric label, mono-formatted numbers, contextual notes column
- 12-column grid

## On restraint

The Apollo White aesthetic is precisely what stops it from becoming "generic SaaS landing page blue." Do not:

- Add cyan/neon "futuristic glow" accents (this drifts into crypto-startup territory)
- Use multiple shades of blue beyond the documented `blue`, `sky`, `steel` tokens
- Use gradient meshes or "tech-y" purple highlights
- Lose the drafting-paper grid (it's what signals "aerospace document" rather than "tech product page")

## Example

See [`examples/spacex-ipo.html`](../examples/spacex-ipo.html) — *SpaceX IPO Briefing: A Trillion-Dollar Private Rocket Company Goes Public*.
