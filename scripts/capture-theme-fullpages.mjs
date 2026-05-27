import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spawn } from "node:child_process";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, "..");
const outDir = path.join(root, "assets", "theme-full-captures");
const chromePath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe";
const port = 9333;

const examples = [
  ["sand-hill", "examples/ai-coding-tools.html"],
  ["pitch-black", "examples/humanoid-robotics.html"],
  ["trading-floor", "examples/nvda-tearsheet.html"],
  ["helvetica-riot", "examples/ai-music-wars.html"],
  ["sunday-press", "examples/d2c-coffee.html"],
  ["apollo-white", "examples/spacex-ipo.html"],
];

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function waitForJson(url, timeoutMs = 15000) {
  const started = Date.now();
  while (Date.now() - started < timeoutMs) {
    try {
      const res = await fetch(url);
      if (res.ok) return await res.json();
    } catch {
      // Chrome is still starting.
    }
    await sleep(200);
  }
  throw new Error(`Timed out waiting for ${url}`);
}

function connect(wsUrl) {
  const ws = new WebSocket(wsUrl);
  let id = 0;
  const pending = new Map();

  ws.addEventListener("message", (event) => {
    const msg = JSON.parse(event.data);
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result);
    }
  });

  return new Promise((resolve, reject) => {
    ws.addEventListener("open", () => {
      resolve({
        send(method, params = {}) {
          id += 1;
          ws.send(JSON.stringify({ id, method, params }));
          return new Promise((res, rej) => pending.set(id, { resolve: res, reject: rej }));
        },
        close() {
          ws.close();
        },
      });
    });
    ws.addEventListener("error", reject);
  });
}

async function capture(client, name, relPath) {
  const filePath = path.join(root, relPath);
  const url = "file:///" + filePath.replace(/\\/g, "/");

  await client.send("Page.enable");
  await client.send("Runtime.enable");
  await client.send("Page.navigate", { url });
  await sleep(4500);

  const metrics = await client.send("Page.getLayoutMetrics");
  const width = 1280;
  const height = Math.ceil(metrics.contentSize.height);
  await client.send("Emulation.setDeviceMetricsOverride", {
    width,
    height,
    deviceScaleFactor: 1,
    mobile: false,
  });
  await sleep(800);

  const shot = await client.send("Page.captureScreenshot", {
    format: "png",
    fromSurface: true,
    captureBeyondViewport: true,
    clip: {
      x: 0,
      y: 0,
      width,
      height,
      scale: 1,
    },
  });
  await fs.writeFile(path.join(outDir, `${name}.png`), Buffer.from(shot.data, "base64"));
}

async function main() {
  await fs.mkdir(outDir, { recursive: true });
  const userDataDir = path.join(root, ".tmp-chrome-theme-capture");
  await fs.rm(userDataDir, { recursive: true, force: true });

  const chrome = spawn(chromePath, [
    "--headless=new",
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${userDataDir}`,
    "--disable-gpu",
    "--hide-scrollbars",
    "--allow-file-access-from-files",
    "about:blank",
  ], { stdio: "ignore" });

  try {
    await waitForJson(`http://127.0.0.1:${port}/json/version`);

    for (const [name, relPath] of examples) {
      const target = await fetch(`http://127.0.0.1:${port}/json/new`, { method: "PUT" }).then((res) => res.json());
      const client = await connect(target.webSocketDebuggerUrl);
      await capture(client, name, relPath);
      client.close();
      console.log(`Captured ${name}`);
    }
  } finally {
    chrome.kill();
    await sleep(500);
    await fs.rm(userDataDir, { recursive: true, force: true });
  }

  console.log(`Saved full-page theme screenshots to ${outDir}`);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
