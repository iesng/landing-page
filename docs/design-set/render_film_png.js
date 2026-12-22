// Rendert film/svg/*.svg als PNG (3840 x 2160) nach film/png/.
// Aufruf: NODE_PATH=$(npm root -g) node render_film_png.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.join(__dirname, 'film', 'svg'), out = path.join(__dirname, 'film', 'png');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.svg'))) {
    const svg = fs.readFileSync(path.join(dir, f), 'utf8');
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await p.screenshot({ path: path.join(out, f.replace('.svg', '.png')), omitBackground: true,
      clip: { x: 0, y: 0, width: 1920, height: 1080 } });
  }
  await b.close();
})();
