// cycle 5: wheel-walk the page top to bottom, one viewport shot per step
// usage: node c5_walk.js <html> <outdir> <w> <h> <zh|en> [normal|rm]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [html, out, W, Hh, lang, mode = 'normal'] = process.argv.slice(2);
const w = +W, h = +Hh, step = h - 84;
(async () => {
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: mode === 'rm' ? 'reduce' : 'no-preference' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + path.resolve(html) + (lang === 'en' ? '?lang=en' : ''));
  await p.waitForTimeout(mode === 'normal' ? 3300 : 900);
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  let i = 0; await p.mouse.move(w / 2, h / 2);
  for (;;) {
    await p.waitForTimeout(700);
    const sy = await p.evaluate(() => Math.round(scrollY));
    await p.screenshot({ path: `${out}/s${String(i).padStart(2, '0')}_y${sy}.png` });
    i++;
    if (sy + h >= H - 2 || i > 30) break;
    let left = Math.min(sy + step, H - h) - sy;
    while (left > 0) { const d = Math.min(96, left); await p.mouse.wheel(0, d); left -= d; await p.waitForTimeout(24); }
  }
  const sw = await p.evaluate(() => document.documentElement.scrollWidth);
  console.log(out, 'height', H, 'scrollWidth', sw, 'shots', i, errs.length ? 'ERR ' + errs.join(' | ') : 'no errors');
  await b.close();
})();
