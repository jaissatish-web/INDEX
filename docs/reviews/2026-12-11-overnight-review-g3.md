# Dalal Desk overnight review G3 — 2026-12-11

Reviewer stance: independent, frustrated beginner on a phone. Rubric: `docs/LESSON_REVIEW_RUBRIC.md` v2.
Scope (review only, no lesson edits): OPEN-03, TRAP-02, TRAP-03, LINE-02, LINE-03.
Method: read full text; parsed every `assets/charts/data/*-scenarios.js` payload and checked
scenario count/roles, dates, timeframe, OHLC sanity, marker times/prices against the actual
candles, and narration numbers against the data; checked breadcrumb/contents/prev-next,
title/meta/canonical/OG/alt, `sitemap.xml`, and `learn.html` linkage.

## Scores

| Lesson | UX /25 | Visual /25 | Clarity /20 | Value /20 | SEO /10 | Total /100 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| OPEN-03 Opening range | 22 | 19 | 18 | 18 | 7 | **84** | PASS |
| TRAP-02 Trapped at round numbers | 22 | 20 | 17 | 16 | 7 | **82** | PASS |
| TRAP-03 Fake breakout | 22 | 19 | 18 | 16 | 7 | **82** | PASS |
| LINE-02 Round numbers x000/x500 | 22 | 18 | 16 | 15 | 7 | **78** | PASS — fix data error first |
| LINE-03 Support/resistance crowd zones | 22 | 17 | 17 | 15 | 7 | **78** | PASS — fix data error first |

All five clear the 75 gate on structure and honesty. LINE-02 and LINE-03 each contain a
wrong number a beginner will spot against the chart; do not present those two as final
until the named fixes land, even though the score passes.

## What is genuinely good (all five)

- **Control:** breadcrumb (Learn › Shelf › Code), path bar (prev → this → next), read time,
  learn/practice/checklist summary box, sticky contents pills, prev/next cards,
  back-to-library, checklist + 3-Check + position-size links. I never felt lost.
- **5 real scenarios each**, in the v2 roles: bigger picture (prev session from 13:00 +
  today, Overview/Zoom toggle), classic, second case, failure/honesty case,
  lookalike + practice with a reveal. Real Nifty/Bank Nifty 5-minute candles,
  13 Oct–6 Nov 2026 (>30 days old on 11 Dec), white interactive Lightweight Charts,
  drag/pinch/crosshair with OHLC legend, index/date/timeframe/source labelled,
  blue prior-close line, numbered markers. No demo candles, no screenshots.
- **Marker accuracy is high:** 68 of 70 markers sit on a real candle and quote its
  actual high/low/close correctly (exceptions below).
- **Simple English:** ~1,600–1,700 words, ~10.5 words/sentence, encouraging tone
  ("you are not foolish", "this is not personal"), key terms (box/poke/acceptance,
  parking/magnet, zone) defined in plain words before use.
- **Honesty framing:** failure case in every lesson, invalidation section, common
  mistakes, practice scored on the read not imaginary profit, journal prompt,
  "education only, no return promised" footer. No tips, no guarantees.

## Cross-cutting fixes (all five, in priority order)

1. **Orphaned from discovery (SEO/UX, −3 SEO each).** None of the five is in
   `sitemap.xml`, and `learn.html` still lists OPEN-03/TRAP-02/LINE-02 as
   "In preparation" with no link (TRAP-03/LINE-03 not linked either). A beginner
   can only reach them via the prev/next chain. Add sitemap entries + Learn-library
   links. Also OPEN-03's Learn title ("Evening plan branches: gap, flat, gap-down")
   does not match the lesson (opening range) — align them. No JSON-LD schema anywhere.
2. **Case 5 answer is visible before the question.** The full morning chart (including
   the outcome) renders above "pause and predict", so the reveal is spoiled. Truncate
   the case-5 chart at the decision candle, or blur/cover the right side until reveal.
3. **5-minute zooms, not 1-minute.** Honestly labelled, so no rubric cap, but v2 prefers
   real 1m low-range zooms for cases 2–3. This is why Visual sits at 17–20, not 21+.
   Also no explicit T / T+10 / T+50 labels on charts (only in practice text).
4. **Orange line never explained in words.** Captions explain only the blue prior-close
   line; the orange dashed round-level/yesterday-high line is left for the beginner to
   guess (axis title aside). One caption clause fixes it.
5. **Previous-day narration vs the visible chart.** Overview shows only prev session
   from 13:00, but case-1 text quotes full-day extremes that are not on screen
   (details per lesson). Either show the full previous session or scope the sentence
   to the afternoon shown. The final prev-day candle is also a Yahoo closing spike
   (e.g. OPEN-03: open=low 22,516, high=close 22,600) that looks like a huge wick —
   worth a footnote or trimming.
6. **"8 min read" is optimistic** for ~1,650 words plus five interactive charts;
   12–15 min is honest. Minor trust point for a frustrated reader.

## Per-lesson findings

### OPEN-03 — 84 PASS
- Strongest base rate of the five: 36 sessions, 32 closed out of the box by 10:30,
  20 of those 32 closed back inside within 30 min, 4 never closed out — arithmetic
  is internally consistent and the lesson drawn ("wait for the hold") follows.
- All narration prices verified against candles (box 22,387–22,524; 09:50 close
  22,551; failure case 23,116 → 23,058 → 22,987; poke 22,758/close 22,739).
- Fixes: (a) **the box itself is not drawn on any chart** — the one object the lesson
  teaches must be imagined; add box high/low lines (extraLine-style) per scenario.
  (b) Case 1 says yesterday "fell from 22,787 to a close of 22,600" but the visible
  prev segment *rises* 22,424 → 22,600; a beginner sees the opposite story.
  (c) "FOMO" and "average" (averaging down) used without a plain gloss.

### TRAP-02 — 82 PASS
- Clean cases; every quoted price verified (53,778 dip, 54,024 reclaim, exact
  23,000/54,500 retest lows, 55,500 magnet day). Case 5 (no crowd = no trade) is
  the best lookalike in the set.
- Fixes: (a) Base rate does not add up: "11 of 29 … magnet" + "15 crossed once or
  not at all" = 26 of 29; the missing 3 (presumably crossed twice) must be stated.
  (b) Overlaps heavily with LINE-02 two lessons later (same concept, same 29-morning
  sample). Differentiate explicitly ("TRAP-02 = the exit door; LINE-02 = which lines
  to draw") or the reader feels they paid twice for one idea.

### TRAP-03 — 82 PASS
- Clearest psychology writing ("did it stay out — and who is now trapped?"), and the
  failure case is correctly inverted (the breakout was real; fading was the trap).
  Narration prices verified, including case-5 acceptance closes.
- Fixes: (a) Case-1 marker 3 (11:45 low 54,624) is **hidden in the default Overview
  view** (overview ends 11:15) — the story's ending only appears after tapping Zoom.
  Extend overview or default case 1 to Zoom. (b) "Yesterday fell hard from 55,867"
  is not visible; shown prev segment is flat ~54,800–54,977. (c) Base rate is only a
  teaching-selection count (3 fake / 1 real) — honest, but v2 wants a rough market
  frequency; even the small-window count used in OPEN-03 would be better.
  (d) "Fade/fading" used 6 times, never glossed.

### LINE-02 — 78 PASS, fix first
- Practical pre-open routine (max five lines) is genuinely usable next session.
- **Data error:** Case 2 narration ends "drifted down to a 54,748 close by 11:50"
  and marker 3 says the same — but the chart data ends 11:30 (last close 54,809),
  so marker 3's timestamp is not in the data and the marker silently never renders
  (`lesson-chart.js` filters unmatched markers). Extend the data to 11:50 or
  rewrite the ending to the 11:30 close. Case-1 markers 2–3 are likewise hidden in
  default Overview.
- Case 3 is labelled "Second case, other index" but is Bank Nifty again, same as
  case 2 — relabel or swap in a Nifty case.
- Same base-rate arithmetic gap as TRAP-02 (11 + 15 = 26 of 29). "Confluence"
  undefined. Duplication with TRAP-02 costs Value/Clarity (see TRAP-02 note).

### LINE-03 — 78 PASS, fix first
- Good core idea (name the people or delete the line) and the two exact 22,498 wick
  tests in case 2 teach wick-vs-close better than any paragraph.
- **Data error (worst in the set):** Case 4 narration and marker 3 both say
  "Low 54,450" — the actual 11:50 candle low is **55,450** and the whole zoom's low
  is 55,295. A 1,000-point error, repeated twice, in the failure case.
- **The zone is never drawn.** A lesson whose thesis is "zones, not thin lines"
  shows only thin dashed lines; no shaded band on any chart. Add a shaded zone band
  (even two boundary lines) or the visual contradicts the text.
- Case 3 labelled "other index" but is Nifty again (case 2 also Nifty).
  Base rate is a teaching count only, no market frequency. "Book very small" and
  "breakeven" need plain glosses. Case-1 "fell from 54,654" not visible in the
  from-13:00 segment (opens 54,317).

## Top fixes for the parent (ordered)

1. LINE-03 case 4: 54,450 → 55,450 (text + marker). LINE-02 case 2: extend data to
   11:50 or correct the 54,748 ending; its marker currently never renders.
2. Add all five to `sitemap.xml` and link them from `learn.html` (remove
   "In preparation"); align OPEN-03's Learn title with the lesson.
3. Draw the taught object: opening-range box lines (OPEN-03), shaded zone band
   (LINE-03); explain the orange line in every caption.
4. Un-spoil case 5 (truncate chart at decision point) in all five.
5. Fix base-rate arithmetic (TRAP-02/LINE-02: account for all 29) and give
   TRAP-03/LINE-03 a real small-window frequency, not just a teaching count.
6. Scope prev-day narration to the visible from-13:00 segment (OPEN-03, TRAP-03,
   LINE-03) and ensure case-1 ending markers show in the default Overview
   (TRAP-03, LINE-02).
7. Relabel/swap the mislabelled "other index" case 3 in LINE-02 and LINE-03;
   gloss FOMO/average/fade/confluence/breakeven on first use.
