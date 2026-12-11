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
