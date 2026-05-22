# Sand Hill

> The longform editorial aesthetic. Cream paper, serif type, warm ochre accent.

## When to use

- Chart-essay articles where prose carries the analysis
- Market reports, state-of-X briefings, venture/policy/research pieces
- Anything that should feel like it could run in a magazine

## When NOT to use

- Dashboards or status pages (use Pitch Black)
- Maximum-density data displays (use Trading Floor)
- Anything that needs personality or playfulness (use Helvetica Riot)

## Design tokens

| Token | Value | Notes |
|---|---|---|
| `--sh-paper` | `#f6f4ee` | warm cream background |
| `--sh-ink` | `#1a1814` | near-black for text |
| `--sh-ink-soft` | `#3a3530` | secondary body color |
| `--sh-ink-muted` | `#6b655c` | tertiary, captions |
| `--sh-accent` | `#c4711a` | warm ochre — section eyebrows, links |
| `--sh-accent-deep` | `#8b4f12` | hover, deeper headlines |
| `--sh-serif` | Fraunces 9pt variable | headlines, body, pull quotes |
| `--sh-sans` | Inter | small UI elements, captions only |

Categorical chart palette: `#c4711a` (ochre), `#3a5a7c` (slate blue), `#7c5a3a` (warm brown), `#5a7c3a` (olive green), `#7c3a5a` (muted plum).

## Voice profile

**Tone:** Measured, magazine-grade, omniscient narrator. Like Stratechery or a16z's Charts of the Week.

**Sentence rhythm:** Long sentences with em-dashes. Subordinate clauses. Trust the reader to follow a complex argument.

**Signature moves:**
- Drop cap on the first paragraph of each section
- Pull quotes for emphasis instead of bold
- Footnoted sources, "as of" attribution inline
- Italic emphasis sparingly, for editorial commentary

**Example opening:**
> Eighteen months ago, the AI coding tools market did not exist as a commercial category. There were AI coding *features* — Copilot autocomplete, ChatGPT pasted into a sidebar — but no one had built a multi-billion-dollar product around them.

## Layout patterns

- Single-column body, ~680px max width
- Generous vertical spacing (48–80px between sections)
- Section eyebrows: small caps, ochre, with a hairline rule before
- Charts sit inside `<figure>` blocks with caption + source line below
- Pull quotes break the column rhythm

## Example

See [`examples/ai-coding-tools.html`](../examples/ai-coding-tools.html) — *The AI Coding Tools Race*.
