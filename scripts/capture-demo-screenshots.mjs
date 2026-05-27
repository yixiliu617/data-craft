import path from "node:path";
import fs from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { chromium } = require("playwright");

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, "..");
const outDir = path.join(root, "assets", "demo-captures");
const themeOutDir = path.join(root, "assets", "theme-full-captures");
const chromePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";

const examples = [
  ["sand-hill", "examples/ai-coding-tools.html"],
  ["pitch-black", "examples/humanoid-robotics.html"],
  ["trading-floor", "examples/nvda-tearsheet.html"],
  ["helvetica-riot", "examples/ai-music-wars.html"],
  ["sunday-press", "examples/d2c-coffee.html"],
  ["apollo-white", "examples/spacex-ipo.html"]
];

await fs.mkdir(outDir, { recursive: true });
await fs.mkdir(themeOutDir, { recursive: true });

const browser = await chromium.launch({
  executablePath: chromePath,
  headless: true
});
const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });

for (const [name, rel] of examples) {
  const filePath = path.join(root, rel);
  await page.goto("file:///" + filePath.replace(/\\/g, "/"), { waitUntil: "domcontentloaded" });
  await page.waitForLoadState("networkidle").catch(() => {});
  await page.waitForTimeout(1800);

  const maxScroll = await page.evaluate(() => Math.max(0, document.documentElement.scrollHeight - window.innerHeight));
  const positions = [0, 0.34, 0.68].map((p) => Math.round(maxScroll * p));

  for (let i = 0; i < positions.length; i += 1) {
    await page.evaluate((y) => window.scrollTo(0, y), positions[i]);
    await page.waitForTimeout(450);
    await page.screenshot({ path: path.join(outDir, `${name}-${i + 1}.png`) });
  }

  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(300);
  await page.screenshot({ path: path.join(themeOutDir, `${name}.png`), fullPage: true });
}

await browser.close();
console.log(`Saved screenshots to ${outDir}`);
console.log(`Saved full-page theme screenshots to ${themeOutDir}`);
