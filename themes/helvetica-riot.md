# Helvetica Riot

> The Bauhaus / Swiss-design / Memphis Group aesthetic. Cream paper, Inter Black, strict primary palette.

## When to use

- Culture / lifestyle / music / sports stories
- Anything where the audience is broader than developers or finance
- When the story has natural drama (lawsuits, fights, races, scandals)
- When you want the piece to feel *fun*

## When NOT to use

- Serious financial work (use Trading Floor)
- Technical documentation (use Pitch Black or Sand Hill)
- Anything where the audience needs gravitas, not personality

## Design tokens

| Token | Value | Notes |
|---|---|---|
| `--hr-paper` | `#f5f1e8` | warm off-white background |
| `--hr-paper-2` | `#ebe6d8` | slightly darker surface |
| `--hr-ink` | `#0a0a0a` | near-black for type and rules |
| `--hr-ink-soft` | `#2c2c2c` | secondary text |
| `--hr-ink-muted` | `#6b6b6b` | tertiary |
| `--hr-line` | `#d4cfc1` | dividing rules |
| `--hr-red` | `#e63946` | primary red — alarms, key moves |
| `--hr-yellow` | `#ffd60a` | primary yellow — highlights, badges |
| `--hr-blue` | `#1d3557` | primary blue — secondary accent |
| `--hr-sans` | Inter (weights 400–900) | **everything visual** |
| `--hr-mono` | JetBrains Mono | kickers, tags, axis labels only |

Strict palette: red, yellow, blue, ink, cream. Avoid greens, purples, pastels. The discipline of the limited palette is what makes the design work.

## Voice profile

**Tone:** Confident-with-attitude. Like a Pentagram-designed annual report or a Mailchimp campaign. Periods are weapons.

**Sentence rhythm:** Three-sentence punches. Yellow inline highlights for key facts. Em-dashes for asides.

**Signature moves:**
- Giant Inter 900 headline (96–128px) with one word in red, underlined with yellow
- Rotated yellow "issue badge" with drop shadow in the top right of hero
- Color-block tiles: yellow, red, blue used as full backgrounds for hero stats
- Lawsuit / matchup grids with cells colored by outcome
- Big quote blocks with oversized yellow quotation marks

**Example opening:**
> Big music sued. Big music *lost.* Twice.

The "*lost*" is red. Period after "Twice." gets a yellow highlight underneath.

## Layout patterns

- Heavy 2–3px black rules between every section
- Tiles have 3px black borders
- Hero numbers in oversized Inter 900 (80–100px) inside color-block tiles
- Geometric shapes (circles, rotated squares) as accents
- Asymmetric placement of issue badges, kickers, callouts

## A note on restraint

Helvetica Riot is the *only* maximalist theme in v1. Don't add more colors. Don't add more shapes. Don't add more weights. The discipline of the strict primary palette + Bauhaus geometric vocabulary is what keeps it from looking like a circus.

## Example

See [`examples/ai-music-wars.html`](../examples/ai-music-wars.html) — *AI Music Wars*.
