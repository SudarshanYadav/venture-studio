// Screenshots the design comps (hero + one mid-page section, desktop 1366 and mobile 390) and measures
// photographic/render image share of the hero viewport. INTERNAL CONCEPT.
// Usage: NODE_PATH=/opt/node22/lib/node_modules node shoot_comps.js
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const ROOT = path.join(__dirname, '..');
const COMPS = ['a', 'b'];
const VIEWS = { desktop: { width: 1366, height: 768 }, mobile: { width: 390, height: 844 } };
(async () => {
  const browser = await chromium.launch();
  const out = {};
  for (const c of COMPS) for (const [vn, vp] of Object.entries(VIEWS)) {
    const page = await browser.newPage({ viewport: vp, deviceScaleFactor: 2 });
    const fontsLoaded = [];
    page.on('response', r => { if (r.url().endsWith('.woff2')) fontsLoaded.push(path.basename(r.url())); });
    await page.goto('file://' + path.join(ROOT, 'comps/src', `comp-${c}.html`), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(ROOT, 'comps', `comp-${c}_hero_${vn}.png`) });
    // image share of the first viewport (union on a 40x40 grid of visible img boxes)
    const share = await page.evaluate((vh) => {
      const imgs = [...document.images].map(i => i.getBoundingClientRect());
      let hit = 0, n = 0; const W = innerWidth;
      for (let y = 0; y < 40; y++) for (let x = 0; x < 40; x++) {
        const px = (x + .5) * W / 40, py = (y + .5) * vh / 40; n++;
        if (imgs.some(r => px >= r.left && px <= r.right && py >= r.top && py <= r.bottom)) hit++;
      }
      return Math.round(1000 * hit / n) / 10;
    }, vp.height);
    // price and CTA above the fold?
    const fold = await page.evaluate((vh) => {
      const b = document.querySelector('#hero .buy .btn'); const p = document.querySelector('#hero .price');
      const r1 = b.getBoundingClientRect(), r2 = p.getBoundingClientRect();
      return { cta_bottom: Math.round(r1.bottom), price_bottom: Math.round(r2.bottom), above: r1.bottom <= vh && r2.bottom <= vh };
    }, vp.height);
    const sizes = await page.evaluate(() => [...new Set([...document.querySelectorAll('h1,h2,p,dt,dd,.big,.price,.btn,.fine,.cap,.chip,.mark,small')].map(e => getComputedStyle(e).fontSize))]);
    const mid = await page.$('#mid');
    await mid.screenshot({ path: path.join(ROOT, 'comps', `comp-${c}_mid_${vn}.png`) });
    out[`${c}_${vn}`] = { image_share_first_viewport_pct: share, fold, font_sizes: sizes, fonts: [...new Set(fontsLoaded)] };
    await page.close();
  }
  await browser.close();
  fs.writeFileSync(path.join(ROOT, 'comps', 'comp-checks.json'), JSON.stringify(out, null, 1));
  console.log(JSON.stringify(out, null, 1));
})();
