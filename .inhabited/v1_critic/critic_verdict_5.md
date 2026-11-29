# Critic verdict: cycle 5 (final)

Run 2026-11-29 on `designer/index.html` after rebuild 4. **Caveat on independence:** this cycle was run in the same session that made rebuild 4 (no separate critic agent). The measurements below are reproducible from the scripts named; the scores are a self-assessment and should be read as such.

## Scores
- fits framing: 9 / 10
- fits sampled inputs: 10 / 10
- fits competitor judgment: 10 / 10 (nothing touched since cycle 4)
- fits axis manifestation: 10 / 10
- Constraint honored: PASS
- Hard limits: PASS (10 of 10)
- Slop gate: not run (one factor below 10)

| Factor | Cycle 4 | Cycle 5 |
|---|---|---|
| fits framing | 9 | 9 |
| fits sampled inputs | 9 | 10 |
| fits competitor judgment | 10 | 10 |
| fits axis manifestation | 9 | 10 |

## Checks run (desktop 1280 and 1440, phone 390 and 320, Chinese and English)

- **Constraint, frames:** `tools/c5_sampler.js` (cycle 4 sampler, path fixed), log `tools/c5_sampler_log.txt`. The word opacity appears in no line. Animation kinds: transform, clipPath, strokeDashoffset, visibility. Only `body` and `header.topbar` hold three background values (the three nights), each a cut. Page errors: none.
- **Hard limits:** forbidden-word grep (limit 3) 0 hits; long-dash grep (limit 6) 0 hits; no new text beyond the fixed sample times and "已送达 / Delivered", which already exists on the PDF bubble.
- **Overflow:** `tools/c5_audit.js`, log `tools/c5_audit_log.txt`: `scrollWidth` equals the viewport at 320, 390, 768, 1280, 1440 in both languages.
- **First screen at 390 x 844 and 390 x 700:** CTA 575 to 631, trial terms 608 to 620, not covered, same as cycle 4 (`c5_first_*`).
- **Receipts:** `tools/c5_ticks.js`. At load: report read 23:14, old files read 21:06, token read 21:17, plans sent. Scrolling: PDF sent → delivered +200 → read +200; plans delivered → read +200; last line cut on the same millisecond as plans read. 390 zh and 1280 en.
- **Margin:** `tools/c5_margin.js` (empty runs between margin text, reduced motion).
- **Walks:** `tools/c5_walk.js` before and after at 1280 zh/en, 1440 en, 390 zh/en; side by side in `screens/c5_compare_*.png`.

## Status of the four cycle-4 rebuild items

| # | Item | Status |
|---|---|---|
| 1 | Receipts | Closed. Two clocked receipts, 0 / 200 / 400; the plans read causes the last line. |
| 2 | Episode clocks | Closed. Month end 23:12/23:14; Day one 21:04 to 21:25; Today keeps the visitor's clock. |
| 3 | Desktop margin | Partly closed. Lane 512 / 576 px, notes at 22 to 24 px, the three date chips large in the margin. Runs over 300 px remain (below). |
| 4 | Manifest | Closed in `borrowings_v5.md` (ornament[0], motion[1], motion[5], S4, S13, rule 6). The 440 ms draft re-cut found on the way is now 420. |

## Unresolved

1. **Desktop margin, runs still over ~300 px** (`tools/c5_margin.js`, 1280 zh / 1440 zh): before "发给客户这一步…" 522 / 589 px (the story stage is tall and the note is tied to the reply's file bar); before "Pro 可以接上你自己的 AI" 359 / 345; before "你核对并批准之前…" 300 / 339; before the last line 406 / 357. Each note is tied to the height of its thing, so closing these means either moving notes off their things or adding margin content that is not in the sample. Left for the owner to judge on the page.
2. **320 px:** text under 11 px inside the scaled product mock and month columns 41 x 92 px. Ruled not a failure in cycle 4 (not a hard limit; design widths are 390 and 1440); unchanged.
3. **Not verified:** real phones at 60 fps, Safari and Firefox (`:has()`, `display: contents`, clip-path), screen reader in the no-script English state. Same list as cycle 4.
4. **ICP loop (pipeline step 14)** has not been run.
