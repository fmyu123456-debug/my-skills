// Usage: NODE_PATH=/opt/node-tools/node_modules node extract.cjs <url> <slug>
// Saves shots/<slug>-desktop.jpg, shots/<slug>-phone.jpg, data/<slug>.json
const { chromium } = require('playwright');
const [url, slug] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const out = { url, slug, ok: false };
  try {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, locale: 'ko-KR' });
    const p = await ctx.newPage();
    await p.goto(url, { timeout: 45000, waitUntil: 'domcontentloaded' });
    await p.waitForTimeout(5000);
    await p.screenshot({ path: `shots/${slug}-desktop.jpg`, type: 'jpeg', quality: 70 });
    await p.evaluate(() => window.scrollTo(0, window.innerHeight * 1.2));
    await p.waitForTimeout(1500);
    await p.screenshot({ path: `shots/${slug}-desktop-2.jpg`, type: 'jpeg', quality: 70 });
    await p.evaluate(() => window.scrollTo(0, 0));
    Object.assign(out, await p.evaluate(() => {
      const cs = (el) => el && getComputedStyle(el);
      const pick = (sel) => {
        const el = [...document.querySelectorAll(sel)].find((e) => e.offsetParent !== null && e.textContent.trim());
        if (!el) return null;
        const s = cs(el);
        return { sel, text: el.textContent.trim().slice(0, 80), family: s.fontFamily, size: s.fontSize, weight: s.fontWeight, lineHeight: s.lineHeight, letterSpacing: s.letterSpacing, transform: s.textTransform, color: s.color };
      };
      const faces = [];
      for (const sh of document.styleSheets) {
        try { for (const r of sh.cssRules) if (r.type === 5) faces.push({ family: r.style.getPropertyValue('font-family'), src: r.style.getPropertyValue('src').slice(0, 200), weight: r.style.getPropertyValue('font-weight') }); } catch (e) {}
      }
      const loaded = [...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family} ${f.weight} ${f.style}`);
      const vids = [...document.querySelectorAll('video')];
      const firstScreenVideo = vids.some((v) => { const r = v.getBoundingClientRect(); return r.top < innerHeight && r.width > innerWidth * 0.4; });
      const navLinks = [...document.querySelectorAll('header a, nav a')].map((a) => a.textContent.trim()).filter(Boolean).slice(0, 15);
      const firstText = [...document.querySelectorAll('h1,h2,p,a,span')].filter((e) => { const r = e.getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight && e.children.length === 0 && e.textContent.trim(); }).map((e) => e.textContent.trim()).slice(0, 25);
      return {
        ok: true, title: document.title,
        bodyBg: cs(document.body).backgroundColor, bodyColor: cs(document.body).color,
        body: pick('p'), h1: pick('h1'), h2: pick('h2'), nav: pick('header a, nav a'),
        faces: faces.slice(0, 20), loadedFonts: [...new Set(loaded)].slice(0, 20),
        videoCount: vids.length, autoplayVideos: vids.filter((v) => v.autoplay || !v.paused).length, firstScreenVideo,
        imgCount: document.images.length, navLinks, firstText,
        pageHeight: document.documentElement.scrollHeight,
      };
    }));
    const ph = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
    await ph.goto(url, { timeout: 45000, waitUntil: 'domcontentloaded' });
    await ph.waitForTimeout(4000);
    await ph.screenshot({ path: `shots/${slug}-phone.jpg`, type: 'jpeg', quality: 70 });
  } catch (e) { out.error = String(e.message).slice(0, 300); }
  require('fs').writeFileSync(`data/${slug}.json`, JSON.stringify(out, null, 2));
  console.log(slug, out.ok ? 'ok' : 'FAIL ' + out.error);
  await b.close();
})();
