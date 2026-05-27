# Conventions

Display and formatting conventions that the six `data-craft` themes share. This document is about how the output is rendered, not about the underlying data.

## Self-contained output

Every `data-craft` HTML file is a single document that opens in any browser.

- No build step, no bundler, no backend
- One file per piece: copy, email, host on GitHub Pages, or paste into a Notion embed
- Charts render via [ECharts](https://echarts.apache.org/) loaded from a CDN
- Fonts load from Google Fonts
- Total runtime dependencies: font links and the ECharts script tag

## Methodology footer

Every piece ends with a `Methodology & sources` block.

The footer names every figure that appears in the piece, with a date and a source. If a figure is an estimate, the footer says so explicitly. This is a formatting convention, not a content rule. Themes apply their own styling to the footer, but the content pattern is the same across all six.

## Estimates are labeled in the rendered output

If a chart includes a value that is not directly disclosed, the label in the rendered chart includes `(est.)` or `est.`.

This is enforced visually:

- Pie/donut slices get `XX% est.` in the slice label
- Bar chart end-labels get `est.` appended
- Tables include `est.` in the cell value
- Series in a legend marked with `(est.)` suffix get rendered as dashed lines, not solid

## File size budget

Soft target: under 100 KB per HTML file, excluding the ECharts CDN bundle.

## Browser support

Modern Chrome, Safari, Firefox, and Edge.

## Print

Each theme should include a `@media print` stylesheet. Browser print should produce a clean printable version, with charts and methodology footer preserved.
