# Export to PDF

Every `data-craft` output is a self-contained HTML file. The simplest PDF path is browser print:

1. Open the HTML file in Chrome or Edge.
2. Press `Ctrl+P` / `Cmd+P`.
3. Destination: Save as PDF.
4. Enable background graphics.
5. Save.

## Automated export with Playwright

For repeatable exports, use a headless browser.

Install Playwright in a separate working folder:

```bash
npm init -y
npm install playwright
npx playwright install chromium
```

This repo includes an optional helper at:

```text
scripts/export-pdf.mjs
```

Run:

```bash
node scripts/export-pdf.mjs examples/ai-coding-tools.html ai-coding-tools.pdf
```

## Print CSS guidance

Each theme should include a `@media print` block.

Checklist:

- Avoid clipped charts.
- Preserve background colors when useful.
- Keep methodology footer readable.
- Avoid page breaks inside key tiles and figures.
- For dark themes, test both screen PDF and print PDF.

This repo does not currently bundle Node dependencies, so PDF export remains optional.
