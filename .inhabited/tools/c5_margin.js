// cycle 5: list empty vertical runs in the desktop margin below the hero (gap between margin items, page px)
// usage: node c5_margin.js <html> <w> <h> <zh|en>
const { chromium } = require('playwright'); const path = require('path');
const [html, W, Hh, lang] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: +W, height: +Hh }, reducedMotion: 'reduce' })).newPage();
  await p.goto('file://' + path.resolve(html) + (lang === 'en' ? '?lang=en' : '')); await p.waitForTimeout(800);
  const r = await p.evaluate(() => {
    const items = [...document.querySelectorAll('.date-chip, .nt, .tail>.elapsed, footer .support-whatsapp, footer .legal')]
      .map(e => { const R = document.createRange(); R.selectNodeContents(e); const rs = [...R.getClientRects()].filter(z => z.width > 0 && z.height > 0); const q = rs.length ? { top: Math.min(...rs.map(z => z.top)), bottom: Math.max(...rs.map(z => z.bottom)) } : { top: 0, bottom: 0 }; return { t: Math.round(q.top + scrollY), b: Math.round(q.bottom + scrollY), n: (e.className + ' ' + e.innerText.trim().replace(/\s+/g,' ').slice(0, 16)) }; })
      .filter(x => x.b > x.t).sort((a, b) => a.t - b.t);
    const start = document.querySelector('#story').getBoundingClientRect().top + scrollY;
    const out = []; let last = start;
    for (const x of items) { if (x.t - last > 0) out.push([x.t - last, x.n]); last = Math.max(last, x.b); }
    return { out, lane: getComputedStyle(document.querySelector('#story .tc')).gridTemplateColumns };
  });
  console.log(W, lang, 'lane', r.lane);
  for (const [g, n] of r.out) console.log((g > 300 ? '  >300 ' : '       ') + g + 'px before ' + n);
  await b.close();
})();
