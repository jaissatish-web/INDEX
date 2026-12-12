# Dalal Desk Lesson Review Rubric — the 75 gate

Every concept lesson is reviewed **as a real user** before it is presented as final.
Reviewer mindset: a serious Indian index trader (beginner to experienced) on a phone,
who wants value in simple English and must feel in control — never jumping around.

## Scoring (100)
| Area | Weight | What earns marks |
|---|---:|---|
| UX & control | 25 | Breadcrumb (Learn > Shelf > Lesson), position in path, sticky contents, prev/next, back-to-shelf, read time, summary box (learn/practice/checklist), consistent section order, mobile no-overflow, one clear next action |
| Visual understanding | 25 | REAL Nifty/Bank Nifty historical candles (>30 days old) on a WHITE TradingView-style chart (own rendering from data, e.g. Lightweight Charts library; never TradingView/video screenshots), previous session + current session overview and zoom of the open, index/date/timeframe/source labelled, annotations tied to actual candles, T/T+10/T+50 story visible, user can drag/zoom/crosshair, no demo candles |
| Concept clarity | 20 | Simple English, one concept, who is trapped, conditions, invalidation/failure case, common mistakes, no transcript copying, no jargon without explanation |
| Market fitness / value | 20 | User can apply next session: pre-open marks, checklist/journal link, practice exercise, honest probability (no tips/guarantees), SEBI-safe education framing |
| SEO & discoverability | 10 | Title/meta description, one H1, semantic headings/anchors, internal links (library, related lesson, tool), image alt text, sitemap entry |

## Gate
- **>=75: PASS** — may publish (draft badge until Satish dictation finalises voice).
- **70–74: FIX** — fix every listed item, then re-review.
- **<70: REWRITE** — restructure/rewrite the lesson and re-review from zero.
Scores must be honest: synthetic/demo candles cap Visual at 10/25; missing contents/breadcrumb caps UX at 15/25; copied transcript/screenshots = automatic fail regardless of total.

## Lesson standard v2 (Satish, 2026-12-11 night)
- Reader may be **new, frustrated, or losing hope**. Very simple, clear, easy English. Short sentences. Encouraging tone. No jargon without a plain explanation. Never make the reader feel stupid.
- **At least 5 chart scenarios per concept:**
  1. Bigger picture: previous day + current day overview (5m, white interactive).
  2. Classic works case — low-range zoom, real **1-minute** candles preferred (index/option traders and source videos use 1m).
  3. Second works case — other index or another day, 1m zoom preferred.
  4. Failure case — the concept fails; honesty builds trust.
  5. Lookalike/trap case + practice case (question to reader, answer reveal).
  If real 1m data for >30-day-old sessions is not legitimately available free, use real 5m zooms labelled honestly — never fabricate 1m from 5m. Fewer than 3 real scenarios caps Visual at 15/25; 5 real scenarios required for Visual >20.
- Base-rate honesty note in every lesson (how often this roughly happens / it is a probability, not a promise).

## Mobile-first gate (Satish, 2026-12-11 night — maximum users are mobile)
Reviewer scores mobile UX /100 separately for home, learn, lesson, market,
tool at 360/390/430px using skill `dalal-desk-mobile-ux`: layout/no-overflow
20, bottom thumb nav + 44px targets 15, type/inputs >=16px 10, white charts
(page scroll never trapped, big Overview/Zoom) 15, lesson flow 10, tools
one-handed 10, performance/CLS 10, accessibility 10. **>=85 pass**;
75-84 fix + re-verify; <75 rework. Auto-caps: horizontal overflow,
scroll-trapping chart, input <16px, content hidden under bottom nav.
