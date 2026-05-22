# data-craft

**Beautiful, themed data displays with Claude. Six visual idioms, six voices, one skill.**

`data-craft` is a Claude Skill that turns data — CSVs, JSON, pasted numbers, or whatever you describe — into self-contained HTML reports, dashboards, tearsheets, and broadsheets. Each theme is a complete visual world with prose to match: a Sand Hill essay reads like a venture brief, a Trading Floor tearsheet reads like a Bloomberg terminal, a Helvetica Riot broadsheet reads like a Bauhaus poster, an Apollo White piece reads like a SpaceX press kit. No build step. No dependencies beyond a CDN. Open in a browser and ship.

![hero gallery](assets/gallery-hero.png)

---

## The themes

Six named themes ship with v1. Each is a complete idiom — typography, color, layout, *and voice*. Pick the one that fits the story.

<table>
<tr>
<td width="33%" valign="top">

### 🏛 Sand Hill
**Editorial · cream · serif**

The longform-essay aesthetic. Cool cream paper, Fraunces serif, warm ochre accent. Measured magazine voice with drop caps and pull quotes. Use for: chart-essay articles, market reports, longform research.

[`→ Example: AI Coding Tools Race`](examples/ai-coding-tools.html)

</td>
<td width="33%" valign="top">

### ⬛ Pitch Black
**Launch · black · grotesque**

The product-launch / status-page aesthetic. Pure black, Geist sans, electric green accent. Short declarative sentences. Use for: state-of-X reports, dashboards, anything that should feel like a Vercel or Linear launch page.

[`→ Example: State of Humanoid Robotics`](examples/humanoid-robotics.html)

</td>
<td width="33%" valign="top">

### 📈 Trading Floor
**Tearsheet · navy · mono**

The Bloomberg terminal aesthetic. Deep midnight navy, IBM Plex Mono everywhere, amber accent. Maximum density per square inch. Clinical voice with "as of" timestamps. Use for: equity tearsheets, finance dashboards.

[`→ Example: NVDA Tearsheet`](examples/nvda-tearsheet.html)

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 🟥 Helvetica Riot
**Broadsheet · primaries · attitude**

The Bauhaus / Swiss / Memphis aesthetic. Near-white paper, Inter Black, strict red-yellow-blue palette. Geometric shapes as data containers. Confident-with-attitude voice. Use for: culture, music, lifestyle, anything spicy.

[`→ Example: AI Music Wars`](examples/ai-music-wars.html)

</td>
<td width="33%" valign="top">

### ☕ Sunday Press
**Letterpress · warm · serif**

The mid-century editorial / letterpress aesthetic. Warm cream paper, Fraunces serif, terracotta and sage accents. Rounded tiles, paper-grain texture. Warm-confident voice. Use for: consumer brand, hospitality, lifestyle.

[`→ Example: The Coffee Wars`](examples/d2c-coffee.html)

</td>
<td width="33%" valign="top">

### 🚀 Apollo White
**Press kit · pale blue · sans**

The aerospace press-kit / NASA spec-sheet aesthetic. Pale blue-grey paper, Inter sans, electric blue accent. Drafting-paper grid overlay. Precise spec-sheet voice. Use for: aerospace, hard tech, scientific R&D, IPO previews.

[`→ Example: SpaceX IPO Briefing`](examples/spacex-ipo.html)

</td>
</tr>
</table>

---

## Install

This is a Claude Skill. To use it, copy the skill folder into your local Claude skills directory:

```bash
git clone https://github.com/your-handle/data-craft.git ~/.claude/skills/data-craft
```

Then in Claude (Code, Desktop, or the API), reference the skill in your prompt. It activates whenever you ask Claude to build a data display, chart, or report. No configuration needed.

> **Note**: For Claude.ai (web), upload the `data-craft/` folder to a Project and add `Use the data-craft skill` to the project instructions.

---

## Usage

Once the skill is installed, just ask. Claude will pick a theme, generate the data structure, and produce a single self-contained HTML file you can open in any browser.

### Examples

**Specify the theme by name:**
```
Build a Sand Hill chart-essay on the state of GPU pricing in 2026,
using public data from Lambda Labs, Runpod, and CoreWeave.
```

**Let Claude pick the theme based on the topic:**
```
Make me a tearsheet for the latest Nvidia earnings.
```
*→ Claude will pick Trading Floor automatically based on the equity-tearsheet framing.*

**Bring your own data:**
```
Here is my CSV. Build me a Helvetica Riot broadsheet showing how
revenue grew across product lines this year. Make it spicy.
```

**Iterate inline:**
```
Switch the accent color to red. Make the headline bigger.
Add a "what's next" callout section at the bottom.
```

### Tips

- Theme names are case-insensitive: `sand hill`, `Sand Hill`, `SandHill` all work
- If a chart number looks wrong, ask Claude to add a methodology footer with sources
- For best results, give Claude the data first, then ask for the visual

---

## Why data-craft

Most "make me a chart" tools produce charts. `data-craft` produces *documents*. The difference matters.

**Voice matches theme.** A Trading Floor tearsheet doesn't just *look* like a Bloomberg terminal — it *reads* like one. Short sentences. "As of" timestamps. Period-heavy prose. Same skill, dramatically different output depending on which theme you pick. No other tool in the Claude skill ecosystem does this.

**Self-contained HTML.** No build step. No npm install. No backend. One file you can email, host on GitHub Pages, or paste into a Notion embed. Charts render via [ECharts](https://echarts.apache.org/) loaded from a CDN. Fonts from Google Fonts. That's it.

**Real examples.** The six examples in this repo aren't lorem ipsum demos. They're complete, polished pieces on real topics — the kind of thing you'd actually publish.

---

## Project structure

```
data-craft/
├── README.md              ← this file
├── LICENSE                ← MIT
├── SKILL.md               ← the skill itself, loaded by Claude
├── themes/                ← reference cards for each theme
│   ├── sand-hill.md
│   ├── pitch-black.md
│   ├── trading-floor.md
│   ├── helvetica-riot.md
│   ├── sunday-press.md
│   └── apollo-white.md
├── examples/              ← the six golden examples
│   ├── ai-coding-tools.html
│   ├── humanoid-robotics.html
│   ├── nvda-tearsheet.html
│   ├── ai-music-wars.html
│   ├── d2c-coffee.html
│   └── spacex-ipo.html
├── assets/                ← README screenshots and thumbnails
└── docs/
    ├── prompting-guide.md ← how to get the best output
    └── methodology.md     ← citation and accuracy rules
```

---

## Influences and acknowledgments

The visual languages in `data-craft` draw on a long tradition of editorial data design that predates AI:

- **Sand Hill** is shaped by the longform editorial tradition — The New York Times Magazine, The Atlantic, Stratechery's chart treatments, and the visual idiom of venture firms publishing chart-of-the-week newsletters.
- **Pitch Black** draws on the modern product-launch aesthetic pioneered by Vercel, Linear, and Anthropic itself.
- **Trading Floor** is an homage to the Bloomberg Terminal — the most aggressive piece of information design in modern finance — and to FT and WSJ data-desk conventions.
- **Helvetica Riot** stands on the shoulders of Bauhaus (Bayer, Tschichold), Swiss design (Müller-Brockmann), and the Memphis Group's primary-color attitude.
- **Sunday Press** takes from mid-century editorial design, letterpress and stationery traditions, and modern warm-design exemplars like Mailchimp's brand work, Toast restaurant menus, and Cup of Jo's layout sensibility.
- **Apollo White** is an homage to the SpaceX press kit, NASA mission-report typography, and the clean modernist aerospace lineage that runs from Saul Bass's NASA work through to today's Heath Ceramics-meets-engineering precision.

Each theme is an *interpretation* of these traditions, not a reproduction. The themes are named to evoke a vibe — they do not claim any brand affiliation. If your eye sees an influence we missed, [open an issue](https://github.com/yixiliu617/data-craft/issues) and tell us.

---

## Roadmap

**v1 (current):** Six themes, six golden examples, single-file HTML output. Full SKILL.md with theme selection logic, voice profiles, and layout patterns.

**v1.1 (next):**
- Pink Sheet — FT-style salmon-cream editorial for financial journalism
- Midnight Build — Linear-coded deep blue for developer tools
- Better CSV/JSON ingestion shortcuts
- Markdown-only export mode for blog posts

**v2 (later):**
- Slide-deck mode (Helvetica Riot poster → 16:9 slides)
- Print/PDF stylesheets per theme
- Theme remixing (your own brand color, our layout)
- Component library for embedding in other docs

Contributions welcome. New themes especially. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## License

MIT. See [LICENSE](LICENSE).

`data-craft` is independent open-source software. It is not affiliated with Anthropic, with any of the publications referenced as influences, or with any of the companies discussed in the example briefings.
