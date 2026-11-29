# Borrowings: v5 (rebuild 4, after critic cycle 4), SIS home page version 2

Written 2026-11-29 after the fourth rebuild of `designer/index.html`, in answer to `v1_critic/critic_verdict_4.md` (9, 9, 10, 9; constraint PASS; hard limits 10 of 10). This file is a **delta**: `borrowings_v4.md` stays the manifest for everything not named here. Where an entry below and v4 disagree, this file wins. The script that made every change is `tools/rb4_patch.py` (plus three hand edits to the draft re-cut, listed in 0.4).

## 0. What rebuild 4 changed

### 0.1 Receipts (critic rebuild item 1)
- `TICK` 260 → 200. The PDF receipt: sent on the landing frame, delivered at 200 ms, read at 400 ms (logged: +200, +200 at 390 zh and 1280 en, `tools/c5_ticks.js`).
- The four visibility timers are gone. The report, old-files and token messages stand at read from the first frame, each with a read time from its own night (below).
- One more receipt on a clock: the plans message (`#plans-msg`, new `w-deliv` word). Sent until its file bar is wholly on screen, then delivered at 200 ms, read at 400 ms, and **on that same frame** the last line (`.elapsed`) is cut: "你在这页待了 N 秒。轮到你回了。" Logged: plans read and elapsed cut at the same millisecond (7815 / 7815 at 390 zh; 8015 / 8015 at 1280 en).
- Reduced motion and no script: plans read from the first frame; the line is cut when it comes on screen (reduced motion) or stays "轮到你回了。" (no script).

### 0.2 Episode clocks (critic rebuild item 2)
`[data-clock]` is removed; the asker's time and his read time are fixed sample times per night. Today keeps the visitor's clock (`[data-ago]`, the PDF receipt, the notes' `[data-stamp]`).

| Section | Night | Asker | His receipt |
|---|---|---|---|
| `#reports` | 月底 / Month end | 23:12 | read 23:14 |
| `#import` | 第一天 / Day one | 21:04 | read 21:06 |
| `#pro` | 第一天 / Day one | 21:15 | read 21:17 |
| `#pricing` | 第一天 / Day one | 21:24 | read 21:25 (clocked) |

### 0.3 Desktop margin (critic rebuild item 3), at 1,120 px and up only
- Lane: `minmax(0, clamp(480px, 40vw, 580px))` (512 px at 1,280; 576 px at 1,440). `.stage` and `.story-stage` scale to it; footer uses the same lane.
- Notes and the last line: `clamp(21px, 1.72vw, 24px)`, weight 500, measure `22rem`.
- Each night's `.date-chip` stands in the margin at the top of its section, `clamp(34px, 3vw, 44px)` bold, still cut grey ↔ paper by the episode (S12, unchanged).
- The five `--rows` tracks are rescaled by lane / 480 with `clamp()` so each note still stands at the height of its thing.
- 900 to 1,119 px and the phone are unchanged.

### 0.4 Principle 4 (420 ms), found while checking item 4
The draft-completing re-cut ran 440 ms. Now 420: strokes at 170 and 250, phrases and record block shown from 330 / 300, re-stamp 300 to 420. Nothing on a clock now exceeds 420 ms except the opening (2,420).

## 1. Entries superseded

- **ornament[0]** = "double ticks as the chat's receipt glyph, on his outgoing messages only. Two of them change, each once, each beside a word: the PDF (sent, delivered, read, from the frame the leaf lands) and the plans (the same three cuts, from the frame its file bar is wholly on screen; its read cuts the last line). The report, old files and token stand at read with their own night's time. The three outgoing bubbles in the hero thread carry grey double ticks with no word and never change: they are the 'before'. Ticks report nothing about SIS; SIS states are carried by tape labels."
- **motion[1]** = "arrival by cut: a message, a caption, a digit, a tick or a whole sheet of paper is not there and then is, on one frame. A receipt advances by cuts on a clock and never with the thumb: two receipts only, each sent 0, delivered 200, read 400."
- **motion[5]**: as v4, with "A receipt's clock 200 between cuts. Only the opening sequence (2,420) lasts longer than 420 ms (Designer principle 4)." and "rate added 400, or 420 when it completes a draft".
- **S4**: the PDF receipt's cuts at 200 and 400 ms (was 260 and 520).
- **S13** = "The plans receipt. Stands at one grey tick and 已发出 / Sent; on the first frame its file bar is wholly on screen (below the top bar, above the bottom edge) a clock starts: two grey and 已送达 / Delivered at 200 ms, two blue, 已读 / Read and 21:25 at 400 ms, and the last line is cut on that frame. Already on or above the screen at load, or gone past the top unseen: read at once with the line. The report, old files and token have no clock."
- **Global rule 6** = "Nothing loops. S1 is 2,420 ms. Every other timed move is 217 ms or less and every re-cut 420 ms or less. A receipt is two cuts on a 200 ms clock, once, for two messages only."
- **Assembly, margin at 1,120 and up**: as 0.3.
