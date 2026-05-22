# Sunday Press

> The warm letterpress / mid-century editorial aesthetic. Warm cream paper, Fraunces serif, terracotta and sage accents.

## When to use

- Consumer brand reports, food & beverage, hospitality, lifestyle
- Marketing roundups, holiday campaigns, retail recaps
- Anything that should feel like a beautifully designed annual report or a vintage retail magazine
- Topics where the audience is broader than developers/finance and warmth matters

## When NOT to use

- Serious financial work (use Trading Floor)
- Technical or scientific reports (use Apollo White)
- Tech product launches (use Pitch Black)
- Anything that needs urgency or hard-edged credibility

## Design tokens

| Token | Value | Notes |
|---|---|---|
| `--sp-paper` | `#fbf4e8` | warm cream background |
| `--sp-paper-2` | `#f5ecda` | slightly darker surface |
| `--sp-ink` | `#2a2520` | warm near-black for text |
| `--sp-ink-soft` | `#4a4039` | secondary body color |
| `--sp-ink-muted` | `#7a6f63` | tertiary, captions |
| `--sp-line` | `#d4cab0` | dividing rules |
| `--sp-terra` | `#c4622d` | terracotta — primary accent |
| `--sp-sage` | `#7a8b6f` | secondary, softer green |
| `--sp-mustard` | `#d4a04a` | highlight / badge color |
| `--sp-navy` | `#2c3e54` | deep structural color |
| `--sp-serif` | Fraunces (variable, opsz 9-144) | headlines, body |
| `--sp-sans` | DM Sans | small UI, body |
| `--sp-mono` | DM Mono | kickers, axis labels |

Strict 5-color palette: terracotta, sage, mustard, navy, cream. Plus ink.

## Voice profile

**Tone:** Warm-confident. The "host who has done this before" energy. Like Cup of Jo, Mailchimp's brand work, or a Toast restaurant menu done well.

**Sentence rhythm:** Sentences flow. Period-comma rhythm rather than stop-stop-stop. Welcoming language without becoming saccharine.

**Signature moves:**
- Fraunces serif at high optical size for headlines (`opsz 144`)
- Italic terracotta for emphasis words inside headlines and body
- Section eyebrows in mono caps with a terracotta tint
- Pull quotes with oversized terracotta `"` mark
- Generous tile padding (28px+)

**Example opening:**
> Five chains. Five playbooks. *One latte.*

The "*One latte*" italic is in terracotta. The previous two phrases are in deep ink.

## Layout patterns

- **The only theme with rounded corners**: `border-radius: 8px/14px` on tiles
- Subtle SVG paper-grain texture via CSS noise filter at low opacity
- Five-color tile system: each entity in a story gets its own color (terra/sage/mustard/navy/cream)
- Generous vertical spacing between sections (72px+)
- Magazine-style pull quotes with left-bordered cards, oversized italic `"`
- Brand mark: terracotta circle with cream inner dot (evokes a stamp/sticker)

## On restraint

The strict 5-color palette and the rounded-corner tile system are what give Sunday Press its identity. Do not:

- Add a sixth color
- Use sharp-corner tiles (those belong to Helvetica Riot)
- Use cool grey backgrounds (use the warm cream)
- Replace Fraunces with another serif

## Example

See [`examples/d2c-coffee.html`](../examples/d2c-coffee.html) — *The Coffee Wars: Five Chains, Five Playbooks*.
