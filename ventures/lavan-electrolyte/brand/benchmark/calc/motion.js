// Motion probe: per site at 1366x768, counts running Web Animations (CSS animations/transitions),
// autoplaying videos and carousel/slider containers, once normally and once with
// prefers-reduced-motion: reduce. Plain headless Chrome, no evasion.
// Usage: NODE_PATH=/opt/node22/lib/node_modules node motion.js slug url [slug url ...]  -> motion.json
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const RES = path.join(__dirname, 'motion.json');
(async () => {
  const a = process.argv.slice(2); const res = fs.existsSync(RES) ? JSON.parse(fs.readFileSync(RES)) : {};
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', proxy: process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY, bypass: '<-loopback>' } : undefined });
  for (let i = 0; i < a.length; i += 2) {
    const slug = a[i], url = a[i + 1]; res[slug] = {};
    for (const rm of ['no-preference', 'reduce']) {
      const ctx = await b.newContext({ viewport: { width: 1366, height: 768 }, reducedMotion: rm }); const p = await ctx.newPage();
      try {
        await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); await p.waitForTimeout(5000);
        let total = 0, maxAnim = 0, videos = 0, carousels = 0;
        const H = await p.evaluate(() => Math.max(document.documentElement.scrollHeight, 768));
        for (let y = 0; y < Math.min(H, 6000); y += 768) {
          await p.evaluate(y => window.scrollTo(0, y), y); await p.waitForTimeout(600);
          const r = await p.evaluate(() => ({
            anim: document.getAnimations().filter(x => x.playState === 'running').length,
            videos: [...document.querySelectorAll('video')].filter(v => !v.paused).length,
            carousels: document.querySelectorAll('[class*="swiper" i],[class*="slick" i],[class*="carousel" i],[class*="slider" i],[class*="marquee" i],[class*="flickity" i]').length }));
          total += r.anim; maxAnim = Math.max(maxAnim, r.anim); videos = Math.max(videos, r.videos); carousels = Math.max(carousels, r.carousels);
        }
        res[slug][rm] = { running_anim_max: maxAnim, running_anim_sum: total, autoplay_videos: videos, carousel_nodes: carousels };
      } catch (e) { res[slug][rm] = { error: String(e).slice(0, 200) }; }
      await ctx.close();
    }
    console.log(slug, JSON.stringify(res[slug])); fs.writeFileSync(RES, JSON.stringify(res, null, 1));
  }
  await b.close();
})();
