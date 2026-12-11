# Lesson review — 2026-12-11 (75 gate)

Rubric: docs/LESSON_REVIEW_RUBRIC.md · Reviewer: independent agent acting as a real user.

## Before upgrade (demo candles, no breadcrumb/contents/path)
| Lesson | UX /25 | Visual /25 | Clarity /20 | Fitness /20 | SEO /10 | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| TRAP-01 | 12 | 9 | 16 | 15 | 7 | **59** | Rewrite |
| OPEN-01 | 12 | 9 | 16 | 16 | 7 | **60** | Rewrite |
| LINE-01 | 12 | 9 | 15 | 15 | 7 | **58** | Rewrite |
Caps applied: synthetic-only candles (Visual ≤10), no contents/breadcrumb (UX ≤15).

## After upgrade (real historical charts + UX control layer)
| Lesson | UX /25 | Visual /25 | Clarity /20 | Fitness /20 | SEO /10 | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| TRAP-01 Stop-loss hunting | 19 | 19 | 17 | 16 | 7 | **78** | PASS (draft) |
| OPEN-01 Flat opening | 20 | 18 | 17 | 17 | 7 | **79** | PASS (draft) |
| LINE-01 Prior close | 19 | 18 | 16 | 16 | 7 | **76** | PASS, borderline |

Real cases (>30 days old, own annotated charts from Yahoo Finance data):
- TRAP-01: Nifty 50, 13 Oct 2026, 5m — wick below prior close 22,363 to 22,289, close back above, reversal to 22,571.
- OPEN-01: Bank Nifty, 30 Sep 2026, 5m — flat open 54,247 vs prior close 54,260, acceptance, 54,787 by 10:15.
- LINE-01: Nifty 50, 23 Oct 2026, 5m — close/acceptance below prior close 22,688, fall to 22,426.

Fixes applied after review: footer synthetic wording corrected, tap-to-zoom charts,
canonical/OG tags, search-language titles, mobile nav collapsed, sticky anchor offset,
LINE-01 Nifty-sized zone, OPEN-01 round level marked, learn.html chips link direct to lessons.

Remaining before final (not draft): Satish dictation; real failure-case chart per lesson;
base-rate honesty note; phone chart label size. Draft badge stays until dictation.

## White interactive chart upgrade re-review (2026-12-11, preview9)
Route: TradingView Lightweight Charts open-source library (Apache-2.0, vendored
locally with licence) fed with real Yahoo Finance 5m OHLC; white theme,
previous session (13:00→close) + today overview, zoom of the open, drag/pinch/
crosshair, prior-close line, numbered markers. Static white SVG fallback kept.
TradingView/video screenshots not used. Yahoo 1m lookback is 7 days, so zoom is
real 5m (1m >30 days old not obtainable; never fabricated).
Sessions: TRAP-01 Nifty 12–13 Oct 2026; OPEN-01 Bank Nifty 29–30 Sep 2026;
LINE-01 Nifty 22–23 Oct 2026. Source-video exact session dates not identifiable
from research notes; sessions chosen to demonstrate concepts, not claimed as
video days.

| Lesson | UX /25 | Visual /25 | Clarity /20 | Fitness /20 | SEO /10 | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| TRAP-01 | 19 | 22 | 18 | 17 | 7 | **83** | PASS |
| OPEN-01 | 19 | 21 | 17 | 17 | 8 | **82** | PASS |
| LINE-01 | 18 | 20 | 18 | 17 | 8 | **81** | PASS |

Reviewer top fixes then applied: sticky breadcrumb/header collision scoped to
site header, mobile header compacted, TOC offset, demo-frame copy reworded,
previous-session truncation disclosed in intro, OPEN loading-phase honesty note,
LINE footer loop removed, TRAP meta updated, TV attribution caption clause,
zoom price margins tightened, elapsed-time marker labels.
Remaining before final: Satish dictation; failure-case chart per lesson;
base-rate honesty note.
