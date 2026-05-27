# Implementation plan

## 1. Gallery-first README

Status: started.

Goal:

- Make the repo understandable in 10 seconds.
- Show the six themes before install instructions.
- Explain that the project is about data-driven research briefings, not generic slides.

## 2. Visual preview selection

Status: documented.

Goal:

- Add a standard workflow where the agent recommends a theme before generating the full output.
- Later: add a tiny `preview.html` gallery page that displays all six thumbnails with use cases and prompt snippets.

## 3. Export to PDF

Status: documented.

Goal:

- Support browser print immediately.
- Later: add `scripts/export-pdf.mjs` plus optional Playwright dependency notes.

## 4. Demo video

Status: script drafted.

Goal:

- Record a 60-90 second demo.
- Show gallery -> prompt -> generated HTML -> methodology footer -> CTA.

## 5. Clearer install paths

Status: started.

Goal:

- Claude Code install.
- Claude.ai project usage.
- Codex / other coding agent usage.

## 6. CSV/topic examples

Status: started.

Goal:

- Add copy-paste prompts for CSV, JSON, finance tearsheet, hard tech briefing, legal/culture briefing, consumer category report.

## 7. Optional slide mode

Status: deferred.

Goal:

- Keep slide mode downstream of the core product.
- Position as "briefing-to-deck export," not as a PowerPoint competitor.

Possible future mode:

```text
Take this data-craft briefing and generate a 6-slide 16:9 executive summary.
Use the same theme language, but simplify each section into one slide.
```
