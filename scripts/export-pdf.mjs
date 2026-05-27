import { chromium } from "playwright";
import path from "node:path";

const input = process.argv[2];
const output = process.argv[3] || input?.replace(/\.html$/i, ".pdf");

if (!input) {
  console.error("Usage: node scripts/export-pdf.mjs input.html [output.pdf]");
  process.exit(1);
}

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 1600 } });

await page.goto("file://" + path.resolve(input), { waitUntil: "networkidle" });
await page.pdf({
  path: output,
  printBackground: true,
  preferCSSPageSize: true,
  margin: {
    top: "0.25in",
    right: "0.25in",
    bottom: "0.25in",
    left: "0.25in"
  }
});

await browser.close();
console.log(`Saved ${output}`);
