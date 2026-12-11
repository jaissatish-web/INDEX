# Dalal Desk RE-REVIEW — MOM-01 & EXIT-01 after fixes — 2026-12-11

Reviewer: independent re-review against `docs/LESSON_REVIEW_RUBRIC.md` (v2),
following G1 (`2026-12-11-overnight-review-g1.md`, MOM-01 = 74 FIX) and
G2 (`2026-12-11-overnight-review-g2.md`, EXIT-01 = 74 FIX).
Method: re-read both lessons in full; parsed `mom01`/`exit01`/`line02`/`line03`
scenario data and checked every narrated price/time/marker against the candles;
checked `learn.html`, `sitemap.xml`, `js/lesson-chart.js`, `css/styles.css`.
Charts verified by data + code inspection, not live-browser rendering.

## Scores

| Lesson | UX /25 | Visual /25 | Clarity /20 | Value /20 | SEO /10 | Total | Was | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| MOM-01 Momentum confusion | 21 | 18 | 16 | 17 | 8 | **80** | 74 | **PASS** |
| EXIT-01 Booking and holding | 21 | 18 | 16 | 16 | 7 | **78** | 74 | **PASS** |

Gate: pass ≥75, fix 70–74, rewrite <70. No caps/automatic fails (real candles,
no copied transcript/screenshots).

## Fixes verified present

1. **Discoverability (the main MOM-01 gap; also EXIT-01): FIXED.**
   All 20 concept lessons (plus legacy `3-check-method.html` and
   `stoploss-hunting.html`, 22 blog files total) are now linked from
   `learn.html` (MOM-01 ×2, EXIT-01 ×2, incl. shelf cards) and each appears
   exactly once in `sitemap.xml`. Neither lesson is orphaned any more.
   Both have unique title/meta description, canonical, OG tags, one H1,
   anchored H2s, prev/next + tool/checklist internal links.
2. **EXIT-01 data errors: FIXED, re-verified candle by candle.**
   - Invented "12:35 — closed at 22,998" is gone. Case 1 now ends
     "12:30 — Price closed at 22,975, the last candle on this chart"
     (data: 12:30 close 22,975.1, last candle). ✔
   - Stall closes now consecutive and exact: 22,571 (10:05), 22,559, 22,545,
     22,545 (10:20, previously skipped), 22,526, 22,516 (10:30, previously
     skipped), 22,498 (10:35) — all match data. ✔
   - Case labels internally consistent now: Case 2 "Second case — a second
     holding case", Case 3 "Classic case — the classic booking case".
     (Order still deviates from rubric classic=2/second=3; minor, see below.)
   - All other narrated values exact: Case 1 09:50 close 22,838, high 22,950
     at 10:45, dip 22,894 at 11:15, 11:35 close 22,962; Case 2 close 54,353
     at 09:25, high 54,653 at 10:30, dip 54,483, 12:05 close 54,619;
     Case 3 high 22,581 at 09:55, 11:10 close 22,491; Case 4 high 23,121 at
     09:40, 10:00 close 22,987, 12:10 close 22,745; Case 5 high 55,599 at
     10:35, pullback close 55,460 at 11:10, 12:55 close 55,585. Markers match.
   - MOM-01 narration also re-verified exact (Cases 1–5 highs/lows/closes).
3. **Case-5 spoiler blur, site-wide: PRESENT.**
   All 20 concept lessons carry exactly one `data-practice="1"` mount, on the
   Case-5 chart (`mom01-s5`, `exit01-s5`, …). `js/lesson-chart.js` adds a
   tap-to-reveal overlay button ("Pause. Predict first. Tap to reveal
   chart.", with aria-label + focus style) before checking the chart library,
   and `css/styles.css` blurs all mount children
   (`filter:blur(16px) saturate(.55);opacity:.6;pointer-events:none`) until
   `.practice-revealed`. The future candles/markers no longer spoil the
   practice question. Caveat: the *whole* chart is blurred, so the user
   predicts from the setup text, not from inspecting pre-pause candles;
   truncating data at the pause point would be better still. Hence Visual
   +1, not +2.
4. **Read time 12 min: PRESENT** on both lessons (and all 20 concept
   lessons). Honest for ~1,550–1,750 words + 5 charts.
5. **Glossary box ("Words we use"): PRESENT** on both (and all 20):
   prior close, wick, close back/reclaim, acceptance, invalidation,
   trapped crowd/fuel, retest, base rate — plain-English definitions.

## LINE-02 / LINE-03 spot-check: BOTH FIXED

- **LINE-03 Case 4**: text now "11:50 — Low **55,450**" and marker 3 reads
  "Low 55,450, buyers trapped" at 11:50. Data: 11:50 candle low = 55,450. ✔
  (Was 54,450 — a 1,000-point typo.) Neighbouring values also exact:
  09:30 close 55,825/high 55,854; closes 55,646, 55,608, 55,540 (10:15–10:25).
- **LINE-02 Case 2**: text now ends "Price drifted down to a **54,809 close
  by 11:30, the last candle on this chart**", caption range 09:15–11:30,
  marker 3 at **11:30** reads "Drifts to 54,809 close". Data: 28 candles
  ending 11:30, last close 54,808.7 ≈ 54,809. ✔ Pokes also exact:
  55,046/close 54,969 (09:15), 55,007/54,901 (09:20), 55,001/54,963 (10:45).

## Remaining deductions (why not higher)

Shared: no 1-minute candles and no line explaining why (5m honestly
labelled); Cases 2–5 are ~2-hour windows without a low-range zoom toggle;
previous day in Case 1 starts 13:00, not full session; static fallback/alt
text only for Case 1; base-rate box still recounts the 5 teaching cases with
no measured frequency (honestly labelled "not statistics", but v2 asks how
often it roughly happens); no JSON-LD; contents links section-level only.

MOM-01 specific: Case 3 confusion example still never says all 25 closes
stayed *above* prior close 54,687 (min close 54,797) — "back inside" at
10:20 means inside the range, which a beginner can misread as below the
line, contradicting the signs list ("crosses the prior close many times").
Glossary misses *tape* (title, base rate, journal prompt) and *fading*.
Parked-crowd claims still stated as fact ("Sellers were still inside").

EXIT-01 specific: H1 "Book the stall. Hold the plan, not the hope." still
has no searchable keyword (title tag does — hence SEO 7, not 8); pathbar
shows "Concept EXIT-01" but no "Lesson X of 20" position (MOM-01 has
"Lesson 4 of 20"); glossary misses *structure* and *averaging*, the two
terms G2 flagged; Case 2/3 order (second before classic) deviates from
rubric scenario order, though labels now match their stories.

## Verdict

Both lessons now clear the 75 gate as drafts pending Satish's dictation:
**MOM-01 74 → 80 PASS; EXIT-01 74 → 78 PASS.** Every claimed fix was found
in the files and, where numeric, matches the candle data. Remaining items
above are polish (1m zooms, measured base rates, lesson-specific glossary
terms, MOM-01 Case-3 wording), not gate blockers.
