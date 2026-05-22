# Pitch Black

> The product-launch / status-page aesthetic. Pure black, modern grotesque, electric green accent.

## When to use

- "State of X" dashboards
- KPI strips, status pages, scoreboards
- Anything that should feel like a Vercel or Linear product page

## When NOT to use

- Long prose pieces (use Sand Hill)
- Financial / equity work (use Trading Floor)
- Anything fun, playful, or culture-coded (use Helvetica Riot)

## Design tokens

| Token | Value | Notes |
|---|---|---|
| `--pb-void` | `#000000` | pure black background |
| `--pb-surface` | `#0a0a0a` | tile background |
| `--pb-surface-2` | `#141414` | hover, deeper layers |
| `--pb-line` | `#262626` | hairlines |
| `--pb-text` | `#ffffff` | primary text |
| `--pb-text-2` | `#a3a3a3` | secondary text |
| `--pb-text-3` | `#6a6a6a` | tertiary, labels |
| `--pb-accent` | `#00ff88` | electric lime — the energy color |
| `--pb-sans` | Geist | headlines, body — grotesque |
| `--pb-mono` | Geist Mono | KPI numbers, kickers |

Categorical chart palette: `#00ff88` (lime), `#5da9ff` (electric blue), `#ff7a59` (coral), `#c084fc` (purple), `#fbbf24` (amber), `#f472b6` (pink).

## Voice profile

**Tone:** Declarative, confident, no apologies. Like an OpenAI launch post or a Linear product page.

**Sentence rhythm:** Short. Period-heavy. Stack three or four short sentences in a row for effect. No subordinate clauses.

**Signature moves:**
- Hero headline with one word in accent green
- KPI strip across the top (4 tiles, mono numbers)
- "// kicker" markers in mono for section labels
- A single dramatic pull-quote in a bordered callout

**Example opening:**
> The robots are real now.

That's the whole opening paragraph. The next line is a chart.

## Layout patterns

- 12-column grid, dense tiles with `border: 1px solid var(--pb-line)`
- KPI hero strip: 4 stat tiles separated by 1px gap
- Subtle scan-line / grid background for atmosphere
- A pulsing green dot indicates "live" status
- Tables are dense — small fonts, tight padding, status tags

## Example

See [`examples/humanoid-robotics.html`](../examples/humanoid-robotics.html) — *The State of Humanoid Robotics*.
