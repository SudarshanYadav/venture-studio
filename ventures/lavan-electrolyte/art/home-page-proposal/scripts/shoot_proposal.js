// Verifies proposal.html renders: screenshots at 1366x768 and 390x844 (top + full page), lists broken images,
// console errors and fonts loaded. Usage: NODE_PATH=/opt/node22/lib/node_modules node shoot_proposal.js
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const ROOT = path.join(__dirname, '..');
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const [n, vp] of Object.entries({ desktop: { width: 1366, height: 768 }, mobile: { width: 390, height: 844 } })) {
    const p = await b.newPage({ viewport: vp }); const errs = []; const fonts = new Set();
    p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(String(e)));
    p.on('response', r => { if (r.url().endsWith('.woff2')) fonts.add(path.basename(r.url())); });
    await p.goto('file://' + path.join(ROOT, 'proposal.html'), { waitUntil: 'networkidle' });
    await p.evaluate(async () => { for (const i of document.images) { i.loading = 'eager'; } window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 800)); window.scrollTo(0, 0); await document.fonts.ready; });
    await p.waitForTimeout(800);
    await p.screenshot({ path: path.join(ROOT, 'screens', `proposal_${n}_top.png`) });
    await p.screenshot({ path: path.join(ROOT, 'screens', `proposal_${n}_full.png`), fullPage: true });
    const broken = await p.evaluate(() => [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')));
    const bgs = await p.evaluate(() => [...document.querySelectorAll('[style*="background-image"]')].map(e => e.style.backgroundImage.slice(5, -2)));
    const missingBg = bgs.filter(u => !require_exists(u)); // placeholder, checked in node below
    const overflow = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
    res[n] = { broken, bg_urls: [...new Set(bgs)], console_errors: errs, fonts: [...fonts], horizontal_overflow: overflow, height: await p.evaluate(() => document.body.scrollHeight) };
    await p.close();
  }
  await b.close();
  for (const n in res) res[n].bg_missing = res[n].bg_urls.filter(u => !fs.existsSync(path.join(ROOT, u)));
  fs.writeFileSync(path.join(ROOT, 'screens', 'proposal-checks.json'), JSON.stringify(res, null, 1)); console.log(JSON.stringify(res, null, 1));
})();
function require_exists() { return true; }
