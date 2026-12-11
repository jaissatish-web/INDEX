# Dalal Desk overnight review G4 — 2026-12-11

Reviewer: independent, as a new/frustrated/losing-hope beginner on a phone.
Rubric: `docs/LESSON_REVIEW_RUBRIC.md` v2. Review only — no lesson files edited.
Lessons: RISK-01, RISK-02, MIND-01, MIND-02, MIND-03.

## Scores

| Lesson | UX /25 | Visual /25 | Clarity /20 | Value /20 | SEO /10 | Total /100 | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| RISK-01 Position size | 21 | 20 | 17 | 17 | 6 | **81** | PASS |
| RISK-02 Daily loss limit | 21 | 20 | 18 | 18 | 6 | **83** | PASS |
| MIND-01 Revenge & recovery | 21 | 21 | 18 | 18 | 6 | **84** | PASS |
| MIND-02 FOMO | 21 | 21 | 18 | 18 | 6 | **84** | PASS |
| MIND-03 Journal & review | 21 | 20 | 17 | 18 | 6 | **82** | PASS |

All five pass the 75 gate as drafts. The fixes below are must-fix before
"final", not blockers for draft publication — except discoverability (fix 1),
which means a real user currently cannot find these lessons at all except by
walking the prev/next chain.

## What was verified (not taken on trust)

- **5 scenarios each, taxonomy honoured:** Case 1 = previous session (from
  13:00) + current day overview with Overview/Zoom buttons; Cases 2–5 =
  morning zooms (classic / second / failure-pain / lookalike + practice with
  `<details>` answer reveal). All dates Oct–early Nov 2026, i.e. >30 days old
  on 2026-12-11. All real 5-minute Yahoo Finance candles, white Lightweight
  Charts rendering, prior-close dashed line, 2–3 annotation marks per chart,
  index/date/timeframe/source labelled in caption and chart footer. No demo
  candles, no screenshots. 5m is labelled honestly; no fabricated 1m.
- **Chart-data match:** parsed all five `assets/charts/data/*-scenarios.js`
  files; HTML `data-chart-id` mounts match scenario codes 5/5 in every
  lesson. Spot-checked every timed quote I could (first-candle O/H/L/C,
  09:25/09:35/10:05/11:00 closes and extremes) against the candle arrays —
  all matched to the rounded point. Examples: RISK-01 Case 1 first candle
  54,980→54,757, low 54,699, 10:05 close 54,233 ✓; MIND-02 Case 1 gap
  57,087−55,914 = 1,173 ✓; RISK-02 Case 2 swing 54,390−53,778 = 612 ✓.
- **Worked-number arithmetic:** all correct. RISK-01 500÷10/25/50 = 50/20/10
  units ✓. RISK-02 2R = ₹1,000; no-limit comparison 500+500+1,000+1,000 =
  ₹3,000 ✓. MIND-01 −500−1,000 = −₹1,500; half-size −500−250 = −₹750 ✓.
  MIND-02 40+120 = 160 points = 4× risk = ₹2,000, quarter size ✓. MIND-03
  −3R+1R = −2R; 3.2/5 over 10 trades is arithmetically possible ✓.
  Derived point distances in case text (227, 94, 259, 264, 181, 619, 256,
  257) all recompute correctly.
- **Base-rate honesty:** every lesson has an "Honest base rate" box that
  counts its own five cases, admits the small chosen sample, and refuses to
  state a probability. MIND-01 Case 5 (revenge would have won) and MIND-02
  Case 4 (runaway day punished waiting) are exactly the honest pain cases
  the rubric wants.
- **No advice/guarantee:** "example only" on every rupee number, charges/
  slippage caveats, education-only footer, no tips, no return claims.
- **UX scaffolding:** breadcrumb (Learn › Shelf › Code), lesson position
  ("Lesson 1 of 2"), read time, learn/practice/checklist summary box, sticky
  contents bar, prev/next, back-to-library, links to practice checklist,
  3-Check, position-size calculator and trade journal. No broken local
  links or missing assets in any of the five files. One H1, canonical, OG
  tags, meta description on all five.
- **Tone:** genuinely kind to a frustrated beginner ("You are not foolish",
  "the feeling is normal"), short sentences, jargon mostly explained
  (long/short, slippage, R, FOMO, averaging).

## Shared deductions (why nothing scores above 84)

1. **Orphaned lessons (SEO 6/10 for all).** None of the five URLs is in
   `sitemap.xml` (only 5 older blog posts are), and `learn.html` contains no
   link to any of them. A search engine and a browsing user both miss them;
   only the prev/next chain reaches them. Fix: add all five to sitemap and
   to the Risk & Survival / Mindset shelves on `learn.html`.
2. **Practice-case spoiler (Visual/Value).** Case 5's chart shows the full
   morning including the outcome while the text says "pause and predict" —
   the answer is visible before the reader writes anything. Same, milder,
   for Cases 2–4. Fix: truncate Case 5 chart data at the decision candle
   (or blur/hide the chart until reveal), then show the full chart inside
   the answer.
3. **No fallback/alt for Cases 2–5 (Visual/SEO).** Only Case 1 has a static
   SVG fallback with alt text. If JS fails, four charts per lesson are blank
   boxes; screen-reader users get nothing for them. Fix: alt text / figure
   caption summary per chart at minimum.
4. **Day-close claims outside the chart window.** Several lessons quote a
   day close/low the chart (ending ~11:00) cannot show — e.g. RISK-02 Case 4
   "day finally closed near 53,975", MIND-01 Case 5 "closed near 25,030",
   MIND-02 Case 4 "closed near 59,086", MIND-03 Cases 3–5 closes. These may
   be true from source data but are unverifiable from the scenario data
   shipped, and a careful reader scrolling the chart will not find them.
   Fix: label "(day close — not shown on this morning chart)" or extend data.
5. **5m, not 1m (Visual capped ~20–21).** Rubric prefers real 1-minute
   zooms for Cases 2–5; honest 5m labelling earns credit, but Visual >21
   needs 1m or richer annotation. T/T+10/T+50 framing is explicit only in
   MIND-03; other lessons use timed bullets (acceptable, less vivid).
6. **Read time understated.** "8 min read" for ~1,750 words plus five
   interactive charts and written exercises is really 12–15 minutes for a
   beginner. A frustrated reader who feels "slow" is the exact reader v2
   protects. Fix: "12 min read · 5 charts".
7. **Three competing end CTAs** (checklist / size tool / journal) instead of
   one clear next action; prev/next below them partially rescues this.

## Per-lesson notes and specific fixes

### RISK-01 Position size — 81 PASS
Strongest maths lesson; Case 5 lookalike (tight stop inside a 181-point
first candle) teaches the real trap. Deductions: worked numbers use
"₹10 per unit" without warning that **index points ≠ option premium** — an
option buyer will misapply this directly (biggest single fix in this batch:
one plain sentence + link to calculator). Unexplained jargon: "calm tape",
"who is parked?", "crowd cluster". Case 2/Case 3 same date is a feature
(same morning, two indexes) but say so in the Case 3 heading so it does not
look like a copy error.

### RISK-02 Daily loss limit — 83 PASS
Clearest behaviour framing; Case 5 lookalike (one stop ≠ limit event) is
excellent and prevents fear-based over-stopping. Fixes: "premium decay"
unexplained; the no-limit comparison quietly uses 4 trades after stating
"max trades = 3" — label it "no limit, no max trades" so the arithmetic
story is unambiguous; "1–3 planned risks is a common teaching range" is the
closest any lesson comes to advice — keep, but keep the "example" framing
attached to it every time.

### MIND-01 Revenge & recovery — 84 PASS
Best tone of the five; Case 5 honesty (revenge won) builds real trust.
Title is 90 chars and will truncate in search results — shorten. "Proof
candle" is used before it is defined; one half-sentence definition at first
use. Case 3 heading promises "waiting gave a fresh, calm read" but price
never reclaimed prior close by 11:15 (high 22,785 < 22,811) — text is
honest about this, heading slightly oversells.

### MIND-02 FOMO — 84 PASS
Chase-distance maths (40→160 points) is the most transferable idea in the
batch; runaway-day pain case is honest. Fixes: "acceptance" and
"breakout/retest" unexplained for a true beginner; Case 3 text says
"climbed to 55,488 by 11:00" (the 11:00 close) while the chart high is
55,599 — fine, but a reader cross-checking the axis may be confused; prefer
"closed near". Title 74 chars, acceptable.

### MIND-03 Journal & review — 82 PASS
T/T+10/T+50 framing and process-score-out-of-5 are concrete and doable in
5 minutes; WAIT-day journaling is a genuinely valuable idea. Deductions:
densest lesson (tags, R, process score, weekly review in one sitting —
consider "start with just the 5-minute entry" as an explicit first step);
Case 4 "failure" is memory's failure, not the journal's — label it so;
title 96 chars, longest of the batch, will truncate; next-lesson card is
just "Back to Concept Library" (end of shelf — acceptable, but a "next
shelf" suggestion would keep momentum).

## Top fixes, in order

1. Add all five lessons to `sitemap.xml` and link them from `learn.html`
   shelves (currently undiscoverable).
2. RISK-01: add index-points-vs-option-premium warning to worked numbers.
3. Truncate/hide Case 5 chart until answer reveal in all five lessons.
4. Alt text / no-JS fallback for Cases 2–5 charts.
5. Label day-close claims that fall outside the chart window.
6. Honest read time (~12 min); shorten MIND-01/MIND-03 titles.
7. Define leftover jargon at first use: premium decay, acceptance,
   breakout/retest, proof candle, tape, parked.
