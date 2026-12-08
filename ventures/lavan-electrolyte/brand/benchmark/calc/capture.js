// Captures benchmark home pages at 1366x768 and 390x844 (top + full page, capped)
// and measures the photographic-imagery share of the first three viewports.
// Plain headless Chrome, default user agent, no bot-detection evasion. If a site blocks it,
// the block is recorded as-is.
// Usage: NODE_PATH=/opt/node22/lib/node_modules node capture.js <slug> <url> [<slug> <url> ...]
// INTERNAL REFERENCE ONLY. Screenshots are never placed in our pages, ads or renders.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const OUT = path.join(__dirname, '..', 'screens');
const RES = path.join(__dirname, process.env.RES || 'coverage.json');
const VIEWS = { d: { width: 1366, height: 768 }, m: { width: 390, height: 844 } };
const MAXH = 9000;

// Close cookie banners and newsletter pop-ups so the page itself is visible.
async function dismiss(page) {
  await page.keyboard.press('Escape').catch(() => {});
  const sels = ['button[aria-label*="close" i]', '[aria-label*="dismiss" i]', 'button:has-text("Accept")',
    'button:has-text("Got it")', 'button:has-text("No thanks")', '.klaviyo-close-form'];
  for (const s of sels) {
    try { const el = page.locator(s).first(); if (await el.isVisible({ timeout: 300 })) { await el.click({ timeout: 1000 }); await page.waitForTimeout(400); } } catch (e) {}
  }
}

// Union of visible raster image boxes per viewport: img/picture (non-SVG), video, canvas and CSS url()
// backgrounds, each clipped to ancestors with overflow other than visible (carousels, masks).
// Sampled on a 40x40 grid so overlapping boxes are not double-counted. Occlusion by text is ignored.
async function coverage(page, vh) {
  return await page.evaluate(async (vh) => {
    const vis = el => { const cs = getComputedStyle(el); return cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.05; };
    const clipRect = el => { let r = el.getBoundingClientRect(); let a = { l: r.left, t: r.top, r: r.right, b: r.bottom };
      for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { if (!vis(p)) return null; const cs = getComputedStyle(p);
        if (cs.overflow !== 'visible' || cs.overflowX !== 'visible') { const q = p.getBoundingClientRect(); a = { l: Math.max(a.l, q.left), t: Math.max(a.t, q.top), r: Math.min(a.r, q.right), b: Math.min(a.b, q.bottom) }; } }
      return (a.r - a.l > 2 && a.b - a.t > 2) ? a : null; };
    const out = [];
    for (let v = 0; v < 3; v++) {
      window.scrollTo(0, v * vh); await new Promise(r => setTimeout(r, 700));
      const W = window.innerWidth, H = window.innerHeight; const photo = [], svg = [];
      for (const el of document.querySelectorAll('*')) {
        const t = el.tagName.toLowerCase(); let kind = null;
        if (t === 'video' || t === 'canvas') kind = 'photo';
        else if (t === 'img') { const s = (el.currentSrc || el.src || '').toLowerCase(); kind = /\.svg(\?|$)|^data:image\/svg/.test(s) ? 'svg' : 'photo'; }
        else if (t === 'svg') { if (el.ownerSVGElement) continue; kind = 'svg'; }
        else { const bg = getComputedStyle(el).backgroundImage; if (bg && bg.includes('url(')) kind = /\.svg|data:image\/svg/.test(bg) ? 'svg' : 'photo'; }
        if (!kind || !vis(el)) continue; const r0 = el.getBoundingClientRect(); if (r0.width * r0.height < 4000) continue;
        const a = clipRect(el); if (!a || a.r < 0 || a.b < 0 || a.l > W || a.t > H) continue; (kind === 'photo' ? photo : svg).push(a);
      }
      const N = 40; let p = 0, s2 = 0;
      for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) { const x = (i + 0.5) * W / N, y = (j + 0.5) * H / N;
        const inside = L => L.some(a => x >= a.l && x <= a.r && y >= a.t && y <= a.b);
        if (inside(photo)) p++; else if (inside(svg)) s2++; }
      out.push({ viewport: v + 1, photo_pct: +(100 * p / N / N).toFixed(1), svg_pct: +(100 * s2 / N / N).toFixed(1) });
    }
    window.scrollTo(0, 0);
    return out;
  }, vh);
}

(async () => {
  const args = process.argv.slice(2); const res = fs.existsSync(RES) ? JSON.parse(fs.readFileSync(RES)) : {};
  const local = args[1].startsWith('file:') || args[1].startsWith('http://127');
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome',
    proxy: process.env.HTTPS_PROXY && !local ? { server: process.env.HTTPS_PROXY } : undefined });
  for (let k = 0; k < args.length; k += 2) {
    const slug = args[k], url = args[k + 1]; res[slug] = { url, visited: new Date().toISOString().slice(0, 10), views: {} };
    for (const [vk, vp] of Object.entries(VIEWS)) {
      const ctx = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: vk === 'm', hasTouch: vk === 'm', locale: 'en-IN' });
      const page = await ctx.newPage(); const r = { status: null, error: null };
      try {
        const resp = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); r.status = resp ? resp.status() : null;
        await page.waitForTimeout(4000); await dismiss(page);
        const h = await page.evaluate(() => document.documentElement.scrollHeight);
        for (let y = 0; y < Math.min(h, MAXH); y += vp.height) { await page.evaluate(y => window.scrollTo(0, y), y); await page.waitForTimeout(250); }
        await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(1500); await dismiss(page);
        r.title = await page.title();
        await page.screenshot({ path: path.join(OUT, `${slug}-${vk}-top.png`) });
        r.coverage = await coverage(page, vp.height); await page.waitForTimeout(800);
        r.full_height = await page.evaluate(() => document.documentElement.scrollHeight);
        const fh = Math.min(r.full_height, MAXH);
        await page.screenshot({ path: path.join(OUT, `${slug}-${vk}-full.jpg`), type: 'jpeg', quality: 70, clip: { x: 0, y: 0, width: vp.width, height: fh }, fullPage: true });
        r.fonts = await page.evaluate(() => [...new Set([...document.querySelectorAll('h1,h2,h3,p,a,button')].slice(0, 300).map(e => getComputedStyle(e).fontFamily.split(',')[0].trim()))].slice(0, 6));
        r.h1 = await page.evaluate(() => { const e = document.querySelector('h1'); return e ? { text: e.innerText.slice(0, 120), size: getComputedStyle(e).fontSize } : null; });
        r.max_heading_px = await page.evaluate(() => Math.max(0, ...[...document.querySelectorAll('h1,h2,h3,[class*="title" i],[class*="heading" i]')].map(e => parseFloat(getComputedStyle(e).fontSize) || 0)));
        r.body_size = await page.evaluate(() => { const e = [...document.querySelectorAll('p')].find(p => p.innerText.length > 40); return e ? getComputedStyle(e).fontSize : null; });
        r.btn_radius = await page.evaluate(() => [...new Set([...document.querySelectorAll('button, a[class*="btn" i], a[class*="button" i]')].slice(0, 80).map(e => getComputedStyle(e).borderRadius))].slice(0, 6));
      } catch (e) { r.error = String(e).slice(0, 300); try { await page.screenshot({ path: path.join(OUT, `${slug}-${vk}-top.png`) }); } catch (_) {} }
      res[slug].views[vk] = r; await ctx.close();
      console.log(slug, vk, r.status, r.error || '', JSON.stringify(r.coverage || ''));
    }
    fs.writeFileSync(RES, JSON.stringify(res, null, 1));
  }
  await browser.close();
})();
