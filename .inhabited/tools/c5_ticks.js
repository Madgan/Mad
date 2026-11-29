// cycle 5: receipt clocks. Logs data-state changes on the PDF bubble and the plans message, the frame the last line is cut,
// and the starting state and read times of the other three receipts. usage: node c5_ticks.js <html> <w> <h> <zh|en>
const { chromium } = require('playwright'); const path = require('path');
const [html, W, Hh, lang] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: +W, height: +Hh } })).newPage();
  await p.addInitScript(() => {
    window.__log = [];
    addEventListener('DOMContentLoaded', () => {
      const t = () => Math.round(performance.now());
      const watch = (sel, name) => { const e = document.querySelector(sel); if (!e) return;
        new MutationObserver(() => __log.push([t(), name, e.getAttribute('data-state')])).observe(e, { attributes: true, attributeFilter: ['data-state'] }); };
      watch('.doc-bubble', 'pdf'); watch('#plans-msg', 'plans');
      const el = document.querySelector('.elapsed');
      new MutationObserver(() => __log.push([t(), 'elapsed', el.innerText.replace(/\s+/g, ' ')])).observe(el, { childList: true, subtree: true });
    });
  });
  await p.goto('file://' + path.resolve(html) + (lang === 'en' ? '?lang=en' : '')); await p.waitForTimeout(3300);
  const others = await p.evaluate(() => ['#report-msg', '#import-msg', '#pro-msg', '#plans-msg'].map(s => { const e = document.querySelector(s); return s + ' ' + e.getAttribute('data-state') + ' ' + e.querySelector('.st .tm').textContent; }));
  console.log(W, lang, 'at load:', others.join(' | '));
  const asks = await p.evaluate(() => [...document.querySelectorAll('.msg.in .mt')].map(e => e.textContent).join(' '));
  console.log('asker times:', asks);
  await p.mouse.move(+W / 2, +Hh / 2);
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < H; y += 60) { await p.mouse.wheel(0, 60); await p.waitForTimeout(40); }
  await p.waitForTimeout(800);
  const log = await p.evaluate(() => __log);
  let last = {}; for (const [t, n, v] of log) { const d = last[n] != null ? ' (+' + (t - last[n]) + ')' : ''; if (n !== 'elapsed') last[n] = t; console.log('  ', t, n, v, d); }
  await b.close();
})();
