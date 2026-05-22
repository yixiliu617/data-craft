# Trading Floor

> The Bloomberg Terminal aesthetic. Deep midnight navy, IBM Plex Mono everywhere, amber accent.

## When to use

- Single-stock tearsheets
- Financial dashboards, equity research, KPI scorecards with dense tabular data
- Anything that should feel like opening Bloomberg at 7am

## When NOT to use

- Long prose pieces (use Sand Hill)
- Anything where readers haven't seen a terminal (use Pitch Black for tech audiences)
- Culture, music, lifestyle (use Helvetica Riot)

## Design tokens

| Token | Value | Notes |
|---|---|---|
| `--tf-bg` | `#0a1428` | deep midnight navy (NOT black — differentiates from Pitch Black) |
| `--tf-surface` | `#0f1a30` | tile background |
| `--tf-surface-2` | `#142340` | hover |
| `--tf-line` | `#1f2d4a` | hairline |
| `--tf-text` | `#e8eef8` | primary text |
| `--tf-text-2` | `#a8b5cc` | secondary |
| `--tf-text-3` | `#6a7896` | tertiary |
| `--tf-amber` | `#ff9933` | the Bloomberg amber — primary accent |
| `--tf-cyan` | `#5dd2ff` | secondary chart color |
| `--tf-up` | `#00d68a` | bullish / positive |
| `--tf-down` | `#ff5552` | bearish / negative |
| `--tf-mono` | IBM Plex Mono | **everything** — headlines, body, data |

Charts use amber as primary, cyan as secondary, plus up/down green/red for directional data.

## Voice profile

**Tone:** Clinical, terse, "as of" attribution everywhere. Like reading a Bloomberg ticker out loud.

**Sentence rhythm:** Heavy use of parenthetical timestamps. Mixed prose and data callouts. Numbers are the headline, prose is the connective tissue.

**Signature moves:**
- Ticker bar at top with brand, issue, "AS OF YYYY-MM-DD HH:MM ET"
- Symbol displayed huge in amber (`NVDA` at 56px)
- "// section title" markers in mono caps
- Dense tables with QoQ / YoY columns in green/red
- Subtle scan-line texture mimicking CRT monitors

**Example opening:**
> `NVDA · $223.47 · $5.32T`

That's the headline. The next line is OHLC candles.

## Layout patterns

- Ticker bar (full width) at the top
- Hero strip: symbol + 3 KPI cells (price, market cap, 52W range)
- 12-column grid below with mixed widths
- Tables get amber row-highlighting for the most recent / focal row
- Footer is a single dense paragraph with every source named

## Example

See [`examples/nvda-tearsheet.html`](../examples/nvda-tearsheet.html) — *NVDA Single-Stock Tearsheet*.
