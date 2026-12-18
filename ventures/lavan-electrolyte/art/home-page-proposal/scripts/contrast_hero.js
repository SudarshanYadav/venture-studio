// Contrast of hero text over the render (comp A and B, desktop + mobile). Hides text, screenshots the hero,
// and writes each text box; contrast_hero.py then takes the darkest 5% of background pixels in each box vs ink.
// Usage: NODE_PATH=/opt/node22/lib/node_modules node contrast_hero.js && python3 -I contrast_hero.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const ROOT = path.join(__dirname, '..'); const OUT = '/tmp/claude-0/s/311494499934/scratchpad/contrast';
fs.mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const c of ['a', 'b']) for (const [n, vp] of Object.entries({ desktop: { width: 1366, height: 768 }, mobile: { width: 390, height: 844 } })) {
    const p = await b.newPage({ viewport: vp });
    await p.goto('file://' + path.join(ROOT, 'comps/src', `comp-${c}.html`), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const boxes = await p.evaluate(() => [...document.querySelectorAll('#hero h1, #hero p, #hero .price, #hero .top a:not(.btn)')].map(e => { const r = e.getBoundingClientRect(); return { sel: e.tagName + '.' + e.className, x: r.left, y: r.top, w: r.width, h: r.height }; }));
    await p.addStyleTag({ content: '#hero h1,#hero p,#hero .price,#hero .top a{color:transparent!important} #hero .top svg{visibility:hidden}' });
    await p.screenshot({ path: path.join(OUT, `${c}_${n}.png`) });
    res[`${c}_${n}`] = boxes; await p.close();
  }
  await b.close(); fs.writeFileSync(path.join(OUT, 'boxes.json'), JSON.stringify(res));
})();
