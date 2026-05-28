# Demo video script

Target length: 35-45 seconds.

Goal: show that `data-craft` turns a topic or dataset into a polished data display and briefing, not just a chart.

## Hook

```text
Most AI chart tools make charts.

data-craft makes publishable HTML data briefings.
```

## Shot list

### 0. Before / after frame

Show:

```text
Old workflow:
Charts here. Notes there. Screenshots everywhere.

New workflow:
Ask for a briefing. Get an elegant HTML report with beautiful charts, useful notes, sources, and methodology.
```

### 1. Show the gallery

Show the README gallery and six themes.

Voiceover:

```text
Each theme has its own design language and writing voice: Sand Hill for longform research, Trading Floor for finance dashboards, Apollo White for hard tech, and so on.
```

### 2. Prompt the agent

Show a prompt:

```text
Use data-craft to build an Apollo White briefing on AI data centers.
Compare GPUs, networking, power, cooling, and capex bottlenecks.
```

Voiceover:

```text
The skill picks the structure, reads the theme card, builds the charts, and writes the methodology footer.
```

### 3. Open the HTML

Show the generated page in browser.

Zoom through:

- masthead
- hero
- KPI strip
- chart
- comparison table
- methodology footer

Voiceover:

```text
The output is a single self-contained HTML file. No app, no backend, no build step.
```

### 4. Show theme switching

Show the same topic in two theme thumbnails.

Voiceover:

```text
Same data. Different visual language. That is the point.
```

### 5. End with use cases

Show text overlay:

```text
Market briefings
Equity tearsheets
Dashboards
Chart essays
Industry roundups
CSV to report
```

Voiceover:

```text
If slides are presentations rebuilt for coding agents, data-craft is data display and briefing rebuilt for coding agents.
```

## Browser recorder

Open:

```text
examples/demo-video-recorder.html
```

Click **Play preview** to rehearse.

Click **Record WebM** to create a browser-recorded video. When the browser asks what to share, choose the current tab or browser window, then download the generated `data-craft-demo.webm`.

## Generated demo assets

Use these scripts to rebuild the demo assets:

```bash
node scripts/capture-theme-fullpages.mjs
python scripts/export-demo-pages.py
python scripts/create_demo_gif.py
python scripts/create_demo_mp4.py
```

The committed GIF lives at `assets/data-craft-demo-45s.gif`.
The committed silent MP4 lives at `assets/data-craft-demo-45s.mp4`.

## CTA

```text
GitHub: github.com/yixiliu617/data-craft

Feedback welcome, especially from analysts, investors, and builders.
```
