# Conventions

Display and formatting conventions that the four `data-craft` themes share. This document is about *how the output is rendered*, not about the underlying data.

## Self-contained output

Every `data-craft` HTML file is a single document that opens in any browser.

- No build step, no bundler, no backend
- One file per piece — copy, email, host on GitHub Pages, or paste into a Notion embed
- Charts render via [ECharts](https://echarts.apache.org/) loaded from a CDN
- Fonts load from Google Fonts
- Total dependencies: two `<link>` tags and one `<script>` tag

## Methodology footer

Every piece ends with a `Methodology & sources` block.

The footer names every figure that appears in the piece, with a date and a source. If a figure is an estimate, the footer says so explicitly. This is a formatting convention, not a content rule — themes apply their own styling to the footer but the content pattern is the same across all four.

## Estimates are labeled in the rendered output

If a chart includes a value that's not directly disclosed, the label in the rendered chart includes `(est.)` — not just in a footnote or methodology section.

This is enforced visually:
- Pie/donut slices get `XX% est.` in the slice label
- Bar chart end-labels get `(est.)` appended
- Series in a legend marked with `(est.)` suffix get rendered as dashed lines, not solid

## File size budget

Soft target: under 100 KB per HTML file (excluding the ECharts CDN bundle, which is cached). All four v1 examples land between 40–55 KB.

## Browser support

Modern Chrome, Safari, Firefox, Edge. No IE. Mobile responsive via CSS breakpoints in each theme.

## Print

Each theme ships a `@media print` stylesheet. Cmd/Ctrl+P from the browser produces a clean printable version (dark themes invert; light themes preserve).
