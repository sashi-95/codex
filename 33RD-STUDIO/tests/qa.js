// 33RD theme QA against a LOCAL Ghost. Usage: BASE=http://localhost:2368 node qa.js
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const BASE = process.env.BASE || 'http://localhost:2368';
if (!/^http:\/\/(localhost|127\.0\.0\.1)/.test(BASE)) throw new Error('local only');
const OUT = path.join(__dirname, 'artifacts'); fs.mkdirSync(OUT, { recursive: true });
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const VIEWPORTS = { d1440: [1440, 900], d1920: [1920, 1080], t768: [768, 1024], t1024: [1024, 768], m375: [375, 812], m390: [390, 844], m430: [430, 932] };
const PAGES = ['/', '/journal/', '/journal/the-weight-of-33/', '/journal/the-friday-promise/', '/journal/the-red-thread/', '/the-33rd-society/', '/collaborations/', '/private-sessions/', '/musashi-ide/', '/welcome/', '/topic/intelligence-brief/', '/no-such-page/'];
const BANNED = ['unlock your potential', 'join us today', "don't miss out", 'game changer', 'revolutionary', 'transform your life', 'limited time offer', 'act now', 'are you ready', 'discover the power of', "in today's fast-paced world", 'our team'];
const ENV_HOSTS = /cdn\.jsdelivr\.net|unpkg\.com|fonts\.googleapis|gravatar|static\.ghost\.org/; // blocked in this sandbox, not theme defects

(async () => {
  const browser = await chromium.launch();
  const report = { base: BASE, date: new Date().toISOString(), results: [], checks: {} };
  for (const [vp, [w, h]] of Object.entries(VIEWPORTS)) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    for (const url of PAGES) {
      const page = await ctx.newPage(); const errors = []; const failed = [];
      page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', e => errors.push('pageerror: ' + e.message));
      page.on('requestfailed', r => failed.push(r.url()));
      const envFailed = () => failed.filter(u => ENV_HOSTS.test(u)).length;
      const t0 = Date.now();
      const resp = await page.goto(BASE + url, { waitUntil: 'load' });
      const loadMs = Date.now() - t0;
      await page.waitForTimeout(150);
      const m = await page.evaluate(() => ({
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        title: document.title,
        desc: (document.querySelector('meta[name=description]') || {}).content || '',
        og: !!document.querySelector('meta[property="og:title"]'),
        canonical: (document.querySelector('link[rel=canonical]') || {}).href || '',
        jsonld: document.querySelectorAll('script[type="application/ld+json"]').length,
        h1: document.querySelectorAll('h1').length,
        text: document.body.innerText,
        links: [...document.querySelectorAll('a[href]')].map(a => a.href),
        imgsNoAlt: [...document.querySelectorAll('img')].filter(i => !i.hasAttribute('alt')).length,
        bytes: performance.getEntriesByType('resource').reduce((s, r) => s + (r.transferSize || 0), 0),
      }));
      await page.addScriptTag({ content: AXE });
      const axe = await page.evaluate(async () => { const r = await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa'] }); return r.violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, target: v.nodes.slice(0, 2).map(n => n.target.join(' ')) })); });
      const lower = m.text.toLowerCase();
      const copy = { q: (m.text.match(/\?/g) || []).length, ex: (m.text.match(/!/g) || []).length, emoji: /\p{Extended_Pictographic}/u.test(m.text.replace(/[\u00A9\u00AE\u2122]/g, '')), banned: BANNED.filter(b => lower.includes(b)) };
      const shotName = `${vp}${url.replace(/\//g, '_') || '_home'}.png`;
      await page.screenshot({ path: path.join(OUT, shotName), fullPage: true });
      report.results.push({ vp, url, status: resp.status(), loadMs, overflow: m.overflow, title: m.title, hasDesc: !!m.desc, og: m.og, canonical: !!m.canonical, jsonld: m.jsonld, h1: m.h1, imgsNoAlt: m.imgsNoAlt, kb: Math.round(m.bytes / 1024), axe, copy,
        consoleErrors: errors.filter(e => !ENV_HOSTS.test(e) && !/ERR_TUNNEL_CONNECTION_FAILED/.test(e) && !(url.includes('no-such') && /404/.test(e))), envErrors: errors.filter(e => ENV_HOSTS.test(e)).length, failed: failed.filter(u => !ENV_HOSTS.test(u)), links: [...new Set(m.links)] });
      await page.close();
    }
    await ctx.close();
  }
  // internal links
  const links = [...new Set(report.results.flatMap(r => r.links))].filter(u => u.startsWith(BASE) && !u.includes('#'));
  const broken = [];
  for (const u of links) { const r = await fetch(u, { redirect: 'manual' }); if (r.status >= 400) broken.push([u, r.status]); }
  report.checks.internalLinks = { checked: links.length, broken };
  // paywall: anonymous visitor must not see paid body
  // (no paid-visibility post exists in the current live content; check runs only when PAYWALL_URL and PAYWALL_TEXT are set)
  if (process.env.PAYWALL_URL) {
    const pw = await (await fetch(BASE + process.env.PAYWALL_URL)).text();
    report.checks.paywall = { url: process.env.PAYWALL_URL, paidBodyExposed: pw.includes(process.env.PAYWALL_TEXT) };
  } else report.checks.paywall = 'not applicable: no paid post in content';
  // keyboard and mobile navigation
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
  await p.goto(BASE + '/');
  await p.keyboard.press('Tab'); const firstFocus = await p.evaluate(() => document.activeElement.className);
  await p.keyboard.press('Tab'); await p.keyboard.press('Tab');
  const toggleFocused = await p.evaluate(() => document.activeElement.classList.contains('nav-toggle'));
  await p.keyboard.press('Enter'); const expanded = await p.getAttribute('.nav-toggle', 'aria-expanded');
  const navVisible = await p.isVisible('#site-nav a[href$="/journal/"]');
  await p.keyboard.press('Escape'); const closed = await p.getAttribute('.nav-toggle', 'aria-expanded');
  report.checks.keyboard = { firstFocus, toggleFocused, expanded, navVisible, closedOnEscape: closed === 'false' };
  await ctx.close();
  // reduced motion
  const rctx = await browser.newContext({ reducedMotion: 'reduce' }); const rp = await rctx.newPage(); await rp.goto(BASE + '/');
  report.checks.reducedMotion = { linkTransition: await rp.evaluate(() => getComputedStyle(document.querySelector('a')).transitionDuration) };
  await rctx.close();
  // review screenshots for people (2x)
  for (const [n, w, h] of [['home-1440', 1440, 900], ['home-390', 390, 844]]) {
    const c = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }); const pg = await c.newPage();
    await pg.goto(BASE + '/'); await pg.screenshot({ path: path.join(OUT, `review-${n}.png`), fullPage: true }); await c.close();
  }
  await browser.close();
  for (const r of report.results) delete r.links;
  fs.writeFileSync(path.join(OUT, 'report.json'), JSON.stringify(report, null, 1));
  // summary
  const bad = report.results.filter(r => r.overflow > 0 || r.axe.length || r.consoleErrors.length || r.failed.length || r.copy.q || r.copy.ex || r.copy.emoji || r.copy.banned.length || r.imgsNoAlt || (r.status !== 200 && !r.url.includes('no-such')));
  console.log('pages x viewports:', report.results.length, 'with issues:', bad.length);
  for (const r of bad) console.log(r.vp, r.url, JSON.stringify({ st: r.status, of: r.overflow, axe: r.axe, ce: r.consoleErrors.slice(0, 2), f: r.failed.slice(0, 2), copy: r.copy, noalt: r.imgsNoAlt }));
  console.log('checks', JSON.stringify(report.checks));
  const meta = report.results.filter(r => r.vp === 'd1440').map(r => `${r.url} desc:${r.hasDesc} og:${r.og} canon:${r.canonical} ld:${r.jsonld} h1:${r.h1} ${r.kb}KB ${r.loadMs}ms env:${r.envErrors}`);
  console.log(meta.join('\n'));
})();
