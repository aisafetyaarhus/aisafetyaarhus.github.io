// Render the flyer (A3 PDF) and the slide (PNG and PDF) with the debug Chrome on port 9334.
// Usage: node render.mjs   (run from this folder)
import { writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const PORT = 9334;

async function openTab(file) {
  const res = await fetch(`http://127.0.0.1:${PORT}/json/new?file://${path.join(here, file)}`, { method: "PUT" });
  const t = await res.json();
  const ws = new WebSocket(t.webSocketDebuggerUrl);
  await new Promise((r) => (ws.onopen = r));
  let n = 0; const w = new Map();
  ws.onmessage = (e) => { const m = JSON.parse(e.data); if (w.has(m.id)) { w.get(m.id)(m); w.delete(m.id); } };
  const send = (method, params = {}) => new Promise((r) => { n += 1; w.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
  // Wait for the web font so the PDF does not fall back to another typeface.
  await new Promise((r) => setTimeout(r, 2500));
  await send("Runtime.evaluate", { expression: "document.fonts.ready.then(()=>true)", awaitPromise: true });
  const close = async () => { ws.close(); await fetch(`http://127.0.0.1:${PORT}/json/close/${t.id}`); };
  return { send, close };
}

const flyer = await openTab("flyer.html");
const fp = await flyer.send("Page.printToPDF", { paperWidth: 11.69, paperHeight: 16.54, printBackground: true, preferCSSPageSize: true, marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0 });
writeFileSync(path.join(here, "ai-safety-aarhus-flyer-A3.pdf"), Buffer.from(fp.result.data, "base64"));
await flyer.send("Emulation.setDeviceMetricsOverride", { width: 1123, height: 1587, deviceScaleFactor: 2, mobile: false });
await new Promise((r) => setTimeout(r, 800));
const fs1 = await flyer.send("Page.captureScreenshot", { format: "png" });
writeFileSync(path.join(here, "ai-safety-aarhus-flyer-A3-preview.png"), Buffer.from(fs1.result.data, "base64"));
await flyer.close();

const slide = await openTab("slide.html");
await slide.send("Emulation.setDeviceMetricsOverride", { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
await new Promise((r) => setTimeout(r, 800));
const ss = await slide.send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: 1920, height: 1080, scale: 1 } });
writeFileSync(path.join(here, "ai-safety-aarhus-slide.png"), Buffer.from(ss.result.data, "base64"));
await slide.close();
console.log("rendered");
