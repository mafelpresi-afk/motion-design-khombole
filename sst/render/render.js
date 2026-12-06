// Rendu image par image de l'aftermovie SST (sst/render/index.html, 1080 × 1920) avec Playwright/Chromium, piloté par renderFrame(t).
// Usage : node render.js stills <outDir> t1 t2 ...      (aperçus PNG)
//   (lancé depuis n'importe où ; le serveur local sert le dossier sst/)
//         node render.js frames <outDir> [fps=30] [dur=96.47] [workers=4]
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '..');   // dossier sst/
const PAGE = process.env.PAGE || 'index.html', VW = +(process.env.VW || 1080), VH = +(process.env.VH || 1920);
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.css': 'text/css', '.json': 'application/json' };
function serve() {
  return new Promise(res => {
    const srv = http.createServer((req, rsp) => {
      const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
      if (!f.startsWith(ROOT) || !fs.existsSync(f)) { rsp.writeHead(404); return rsp.end(); }
      rsp.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(rsp);
    }).listen(0, () => res(srv));
  });
}
async function openPage(browser, port) {
  const page = await browser.newPage({ viewport: { width: VW, height: VH }, deviceScaleFactor: 1 });
  page.on('console', m => { if (m.type() === 'error') console.error('PAGE:', m.text()); });
  page.on('pageerror', e => console.error('PAGEERR:', e.message));
  await page.goto(`http://127.0.0.1:${port}/render/${PAGE}`);
  await page.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  return page;
}
(async () => {
  const [mode, outDir, ...rest] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  const srv = await serve(); const port = srv.address().port;
  const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--disable-lcd-text', '--force-color-profile=srgb'] });
  if (mode === 'stills') {
    const page = await openPage(browser, port);
    for (const ts of rest) {
      const t = parseFloat(ts);
      await page.evaluate(t => renderFrame(t), t);
      await page.screenshot({ path: path.join(outDir, `still_${t.toFixed(2)}.png`) });
    }
  } else {
    const fps = parseFloat(rest[0] || 30), dur = parseFloat(rest[1] || 96.47), nW = parseInt(rest[2] || 4);
    const N = Math.round(fps * dur); const t0 = Date.now(); let done = 0;
    await Promise.all([...Array(nW)].map(async (_, w) => {
      const page = await openPage(browser, port);
      const cdp = await page.context().newCDPSession(page);
      for (let i = w; i < N; i += nW) {
        const t = i / fps;
        await page.evaluate(t => renderFrame(t), t);
        const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 96, optimizeForSpeed: false });
        fs.writeFileSync(path.join(outDir, `f_${String(i).padStart(5, '0')}.jpg`), Buffer.from(data, 'base64'));
        if (++done % 90 === 0) console.log(`${done}/${N} frames  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
      }
    }));
  }
  await browser.close(); srv.close();
})();
