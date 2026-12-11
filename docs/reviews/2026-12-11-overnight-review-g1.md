# Dalal Desk overnight review G1 — 2026-12-11

Reviewer: independent, as a new/frustrated Indian index trader on a phone.
Rubric: `docs/LESSON_REVIEW_RUBRIC.md` incl. v2 (5 scenarios, simple English, base-rate).
Method: read all 5 lessons; loaded every chart data file in Node and checked
scenario codes vs `data-chart-id`s, candle counts, OHLC sanity, time order, and
narration numbers/times against the actual data values; checked UX layer,
SEO meta, sitemap and internal links. No lesson files were edited.
Note: charts were verified by data + code inspection (`js/lesson-chart.js`),
not by rendering in a live browser.

## Scores

| Lesson | UX /25 | Visual /25 | Clarity /20 | Value /20 | SEO /10 | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| TRAP-01 Stop-loss hunting | 21 | 19 | 17 | 16 | 8 | **81** | PASS |
| OPEN-01 Flat opening | 21 | 17 | 17 | 16 | 8 | **79** | PASS |
| LINE-01 Prior close | 21 | 18 | 17 | 16 | 8 | **80** | PASS |
| MOM-01 Momentum confusion | 20 | 17 | 16 | 16 | 5 | **74** | FIX |
| MOM-02 Sideways chop | 20 | 17 | 18 | 17 | 5 | **77** | PASS (fix SEO) |

Gate: pass ≥75, fix 70–74, rewrite <70. No synthetic candles, no copied
transcript/screenshots found, so no caps/automatic fails apply.

## What is genuinely good (all 5)

- **5 real scenarios each**, codes in HTML match data files exactly
  (`trap01-s1..s5`, `open01`+`open01-s2..s5`, `line01-s1..s5`, `mom01-s1..s5`,
  `mom02-s1..s5`); all referenced local files exist. White interactive
  Lightweight-Charts rendering, prior-close dashed line, drag/pinch/crosshair,
  index/date/timeframe/source in every caption, all sessions >30 days old
  (latest: MOM-01 Case 3, 2 Nov 2026). OHLC sanity and time order clean.
- **Scenario roles follow v2**: Case 1 bigger picture (prev session from 13:00
  + today, Overview/Zoom toggle), Cases 2–3 works/second case, Case 4 failure,
  Case 5 lookalike + practice with questions and `<details>` answer reveal.
- **UX layer complete**: breadcrumb Learn › Shelf › Lesson, "Lesson N of 20",
  8-min read time, 3-box summary (learn/practice/checklist), sticky contents,
  prev/next, back-to-library, checklist + position-size tool links, draft badge.
- **Simple English**: ~1,400–1,550 words/lesson, average sentence ≈8.6–8.8
  words, encouraging tone ("you are not foolish", "WAIT is also a decision").
  Jargon mostly explained in place (cluster, wick, acceptance, fuel, overlap,
  pullback, zone, averaging).
- **Honesty**: base-rate box in every lesson ("chosen to teach, not
  statistics… probability, not a promise"), invalidation section, common
  mistakes, education-only disclaimer, no tips/guarantees. SEBI-safe framing.
- **SEO basics**: unique title/meta description, canonical, OG tags, one H1,
  anchored H2s, descriptive aria-labels on every chart, alt text on Case 1 image.

## Shared fixes (all 5, in priority order)

1. **Practice Case 5 spoils itself.** The full chart including the future
   (right side to 11:15) is visible while the text says "Stop here. Do not
   look at the right side yet." A frustrated user will look. Hide/truncate
   Case 5 data until reveal (e.g. load only up to the pause point, swap in
   full data on reveal), or blur the right portion.
2. **No 1-minute candles.** All scenarios are honestly labelled 5-minute,
   which v2 allows only if real 1m is not legitimately available free — but
   the lessons never say that. Add one line in "Five real cases" ("5-minute
   candles; 1-minute zooms coming when a clean free source is confirmed") or
   source real 1m. Also Cases 2–5 are 2-hour windows (25 candles), not
   low-range zooms of the open; on a phone the key first candles are small.
   Add a Zoom view (first 30–45 min) to Cases 2–5 like Case 1 has.
3. **Previous day is only from 13:00** in Case 1 (caption admits it). Rubric
   asks previous day + current day; either extend to full prev session or
   keep the honest label and accept the small Visual deduction.
4. **No static fallback for Cases 2–5.** Only Case 1 has an SVG fallback; if
   JS or a data file fails, four charts are blank boxes with captions.
5. **Base rate gives no actual rate.** It honestly says the 5 cases are not
   statistics, but v2 asks "how often this roughly happens". Add a rough,
   sourced frequency or explicitly say "we have not measured this yet"
   instead of implying a base rate. Do not invent a percentage.
6. **Parked-crowd claims stated as fact** ("Buyers stayed overnight. Their
   stops sat just below that line", "a big buyer needs sellers"). Candles
   cannot prove who was parked. Soften to "likely / usually" once per lesson
   so a beginner does not learn mind-reading as fact.
7. Minor: "8 min read" understates 5 charts + practice (closer to 12);
   contents links are section-level only (no jump to Case 1–5); unexplained
   jargon remains: *fade/fading* (LINE/MOM), *tape* (MOM-01), *squeeze*
   (LINE-01), *retest* explained in TRAP-01 but used bare elsewhere;
   no JSON-LD; alt text only on Case 1 image (others rely on aria-label).

## Per-lesson findings

### TRAP-01 — 81 PASS
Narration verified exact against data: Case 1 open 22,367, wick 22,289, close
22,437, 22,581 high at 09:55; Case 2 54,738→55,151→55,364; Case 3 poke
55,867, 10:05 close 55,450, low 55,248; Case 4 close 22,529, low 22,420 at
10:40; Case 5 54,212/54,217, high 54,654 at 10:00, 11:10 close 54,338.
Fixes: shared list; Case 1 zoom ends 10:45 while overview ends 11:15 —
caption does not state the zoom range; "big buyer needs sellers" framing
(see shared #6); previous/next "Previous" is just back-to-library (fine for
Lesson 1, but label it as such).

### OPEN-01 — 79 PASS
Data exists across two files (`open01-chart-data.js` = Case 1, legacy shape
without timeframe/source fields — renderer defaults correctly to 5/Yahoo;
`open01-scenarios.js` = Cases 2–5). Consolidate into one scenarios file for
maintainability.
Narration errors to fix:
- Case 3: "Dips stayed above 22,699" is **false for wicks** — lows were
  22,657 (09:15) and 22,680 (09:20); only *closes* stayed above (min close
  22,717). Change to "Closes stayed above the line. Wicks poked below."
- Case 1: "09:15–09:25 acceptance… at 54,429 and then 54,596" — 54,596 is
  the 09:20 close; label it 09:15–09:20.
- Case 4 "crossed the line about six times" verified (exactly 6 close
  crossings); Case 2/5 numbers verified exact.

### LINE-01 — 80 PASS
Narration mostly exact (Case 1 09:30 close 22,682, low 22,424 at 11:00;
Case 3 low 22,387, reclaim close 22,636, high 22,706; Case 4 first close
54,757, low 54,139, every later high below 54,926; Case 5 range
22,654–22,804, close 22,735).
Fix: Case 2 "Dips stayed above 54,267" — the 09:25 candle's low was 54,239,
below the line; closes stayed above. Same wick-vs-close wording fix as
OPEN-01. This distinction is the lesson's own core idea, so it must be exact.

### MOM-01 — 74 FIX
- **SEO/discoverability**: MOM-01 (and MOM-02) are **missing from
  `sitemap.xml` and not linked anywhere in `learn.html`** — reachable only
  via the prev/next chain. Add both to sitemap + Learn shelf. This alone is
  most of the gap to PASS.
- Case 3 "confusion" (Bank Nifty 2 Nov): all 25 closes stayed **above** prior
  close 54,687 and range was 54,776–55,046; narration numbers are exact, but
  as a confusion example it reads as "above the line all morning, went
  nowhere" — say that explicitly, or pick a case that crosses the line like
  the signs list promises ("crosses the prior close many times").
- Case 1 "Yesterday was a small, confused day near 22,623": prev-session
  (from 13:00) range was 22,559–22,669, plausible; numbers otherwise exact
  (high 22,950 at 10:45; Case 2 low 54,738 at 11:10; Case 4 low 22,371 at
  11:15; Case 5 exact).
- "Tape" used in journal/base-rate without explanation.

### MOM-02 — 77 PASS (fix SEO)
Strongest clarity/value of the five ("no trapped crowd + no acceptance = no
trade", WAIT with a trigger). Same sitemap/learn.html orphan problem as
MOM-01 — fix before promoting.
Narration fixes:
- Case 5 answer: "Price reached 55,070 by 11:05" — data high is **55,074 at
  09:40** (11:05 high 55,071). Correct value/time; aria/marker also say
  55,070.
- Case 2 box "between about 54,768 and 55,002" excludes the first candle's
  high 55,043 — "about" covers it, but say "after the first candle".
- Case 3 open stated 55,406 vs data 55,407 (rounding, harmless).
- Verified: Case 1 exactly 6 crossings, 94-point box; Case 4 poke 23,019/
  close 22,975, 11:05 close 23,002, all later lows above 23,000, high
  23,110 at 11:55; Case 5 every close above 54,714 (min close 54,886).

## Top fixes for the parent agent

1. Add MOM-01 + MOM-02 to `sitemap.xml` and link them from `learn.html`
   (Momentum & Confusion shelf) — lifts MOM-01 over the gate.
2. Stop Case 5 practice charts from showing the future before reveal (all 5).
3. Fix wick-vs-close wording: OPEN-01 Case 3, LINE-01 Case 2; fix MOM-02
   Case 5 high (55,074 at 09:40); fix OPEN-01 Case 1 time label.
4. Add Zoom (first 30–45 min) to Cases 2–5 and state why candles are 5m not
   1m; add static fallbacks for Cases 2–5.
5. Make base-rate box give a real rough frequency or admit it is unmeasured;
   soften parked-crowd certainty to "likely".

## Re-review after fixes (2026-12-11)
MOM-01 re-scored **80/100 PASS** (UX 21, Visual 18, Clarity 16, Value 17, SEO 8; was 74).
Sitemap/learn.html orphaning, Case-5 spoiler blur, 12-min read time and glossary verified present.
Full detail: `docs/reviews/2026-12-11-overnight-rereview-mom01-exit01.md`.
