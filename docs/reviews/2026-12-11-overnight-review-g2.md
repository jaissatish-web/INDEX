# Dalal Desk Overnight Review G2 — 2026-12-11

Reviewer: independent, as a real frustrated beginner on a phone. Rubric: `docs/LESSON_REVIEW_RUBRIC.md` v2.
Scope (review only, nothing edited): ENTRY-01, ENTRY-02, EXIT-01, EXIT-02, OPEN-02.
Method: read every lesson in full; parsed all five `assets/charts/data/*-scenarios.js` files and
checked narrated opens/closes/highs/lows/times against the actual candles; checked breadcrumb/TOC/
prev-next/summary markup, internal-link targets, `learn.html` linkage and `sitemap.xml`.

## Scores

| Lesson | UX /25 | Visual /25 | Clarity /20 | Value /20 | SEO /10 | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| ENTRY-01 Early vs Late Entry | 21 | 19 | 16 | 15 | 6 | **77** | PASS (draft) |
| ENTRY-02 First Candle Entry | 21 | 19 | 16 | 16 | 7 | **79** | PASS (draft) |
| EXIT-01 Booking and Holding | 21 | 17 | 15 | 15 | 6 | **74** | **FIX, then re-review** |
| EXIT-02 Partial Booking | 21 | 18 | 16 | 17 | 7 | **79** | PASS (draft) |
| OPEN-02 Gap Up / Gap Down | 21 | 19 | 17 | 16 | 7 | **80** | PASS (draft) |

No automatic fails: no copied transcript, no screenshots, no demo candles. All 25 scenarios are real
Nifty/Bank Nifty 5-minute Yahoo candles, 13 Oct–6 Nov 2026 (all >30 days old on 11 Dec), white
interactive Lightweight Charts, prior-close line, index/date/timeframe/source labelled in captions.

## Cross-cutting findings (all five lessons)

### Strengths
- **UX template is genuinely good**: breadcrumb (Learn › Shelf › Code), sticky contents bar,
  learn/practice/checklist summary box, consistent section order, prev/next, back-to-library,
  draft badge. A lost beginner always knows where they are. All internal link targets exist.
- **Simple English is real**: ~1,550–1,800 words, average sentence ~10 words, short paragraphs,
  encouraging tone ("please do not blame yourself", "Neither is stupid"). This is the v2 voice.
- **SEBI-safe throughout**: education-only framing in hero, captions and footer; no tips, no
  return promises; EXIT-01/EXIT-02 explicitly say "not advice for any live position". Imperatives
  ("size must fall") are plan-discipline, not trade calls. No change needed.
- **Five scenarios each**, in rubric order (bigger picture with prev-day overview → classic →
  second → failure → lookalike/practice), 3 annotation markers per chart tied to real candles.

### Deductions applied to every lesson
1. **The practice case is spoiled by its own chart.** Case 5 says "pause and predict / do not open
   the answer yet", but the chart above the question already shows the full future, and its markers
   give the answer away ("3 · Still sideways", "3 · Later high 54,064", "3 · Close 23,262").
   A beginner cannot un-see it. This is the single biggest visual/value flaw in the batch.
   Fix: truncate case-5 data at the decision point (or blur/hide markers 2–3) until reveal.
2. **No 1-minute candles; "zoom" is not a low-range zoom.** Cases 2–5 are 5m over ~2 hours
   (09:15–11:15 or longer), honestly labelled, which rubric v2 allows — but Visual cannot go
   above ~19–20 without the 1m/low-range treatment index/option traders actually use.
3. **Only Case 1 has a static fallback image/alt text.** With JS off or the chart library failing,
   cases 2–5 are blank boxes. Alt text exists only for case 1 (SEO + accessibility deduction).
4. **Same days recycled across lessons.** 15 Oct, 21 Oct, 29 Oct, 2/3/5 Nov, 13 Oct reappear in
   2–3 lessons each (e.g. 21 Oct is EXIT-01 case 4, EXIT-02 case 2 and OPEN-02 case 4). Within a
   lesson the five days are distinct, but a user walking the path gets déjà vu and less new proof.
5. **SEO: none of the five is in `sitemap.xml`, and none is linked from `learn.html`** (0 matches).
   They are reachable only via the prev/next chain — orphaned for search and for library browsers.
   Title/meta/canonical/OG/one-H1/anchors are otherwise good; no structured data.
6. **"8 min read" understates it** — ~1,600 words plus five charts to inspect is 12–15 min for a
   beginner. Pathbar shows concept code but not position ("Lesson X of Y" / progress dots unused).
7. **Base-rate honesty is uneven.** ENTRY-02 (10 of 28 sessions) and OPEN-02 (3 of 7 gaps) cite a
   real counted sample with dates — good, though the sample itself isn't in the repo to verify.
   ENTRY-01/EXIT-01/EXIT-02 only recount their own five teaching cases ("holding paid in three"),
   which is circular: cases chosen to teach cannot double as a base rate. They do say "not a win
   rate", which saves honesty, but a frustrated beginner deserves the ENTRY-02 treatment everywhere.

## Per-lesson findings

### ENTRY-01 — 77 PASS
- Narration matches data almost everywhere (checked 09:15/09:50/10:45, failure close below line,
  gap case). One error: Case 3 says at 09:25 price "closed at 23,942 and touched 23,946" — that
  candle's high **is** 23,942; 23,946 was touched at 09:30. Fix the sentence.
- Case 3 is really a second failure (late chase), so "second works case" is missing; the lesson
  still teaches, but label it honestly or swap in a clean second works case.
- Jargon mostly explained (invalidation, averaging, chasing). "Retest" in the summary box is not.
- H1 carries the keyword; SEO held back only by sitemap/library orphaning (see cross-cutting).

### ENTRY-02 — 79 PASS
- Best base rate in the batch; "colour vs position" is taught kindly and clearly; failure case
  (27 Oct snap-back) is exactly the honesty a stopped-out beginner needs.
- One narration error: Case 5 answer says price "then fell to 53,626" — 53,626 was the **first**
  candle's own low; the 09:25 candle's low was 53,707. Reword so the sequence is true.
- Case 3 (15 Oct) is the same morning as ENTRY-01 Case 1 — a path-walking user has just seen it.
- "Acceptance" is defined here (good); keep that definition consistent in OPEN-02.

### EXIT-01 — 74 FIX (do not finalise until fixed and re-reviewed)
- **Invented data point**: Case 1 narration claims "12:35 — price closed at 22,998". The chart
  data ends at 12:30 (close 22,975) and the caption itself says "to 12:30". There is no 12:35
  candle. A beginner cross-checking the crosshair finds a number that isn't there — trust damage
  out of proportion to the size of the error. Delete or correct to the 12:30 close.
- **Cherry-picked stall closes**: Case 3 lists closes "22,571, 22,559, 22,545, 22,526, 22,498" as
  the stall sequence, silently skipping 10:20 (22,545) and 10:30 (22,516). Direction is true,
  sequence is curated. List consecutive closes or say "selected closes".
- **Swapped case labels**: Case 2 is headed "Classic case — a second holding case" and Case 3
  "Second case — the classic booking case". The kicker and the story contradict each other.
- H1 "Book the stall. Hold the plan, not the hope." has no searchable keyword (title tag is fine).
- "Structure", "averaging" used without the plain explanation ENTRY-01 gives.

### EXIT-02 — 79 PASS
- Most practically valuable lesson: charges, slippage and single-lot-can't-split honesty is rare
  and exactly what a small beginner needs. Practice exercise (compare three exits with charges)
  is the best in the batch.
- **Case 1 narration omits the scary part**: "price travelled, stalled, then travelled again" —
  in the data, Bank Nifty first **fell ~370 points** from the 57,087 open to 56,718 by 09:30
  before recovering. A beginner who lived that dip will feel the lesson is hiding pain. Name it:
  it actually strengthens the partial-booking story (nerves through the dip).
- Case 4 ("failure") shows partial booking winning; there is no case where partial booking itself
  hurts (e.g. remainder reverses through invalidation). Add/swap one true cost case.
- "Slippage", "momentum", "extremes" unexplained for a first-time reader.

### OPEN-02 — 80 PASS (strongest of the five)
- Clearest trapped-crowd teaching, real counted base rate, pre-open three-lines routine a user can
  apply next session, honest "gap fill is not a promise".
- **Title promises gap down; only 1 of 5 cases is a gap down** (Case 3, 22 Oct); four are gap-ups.
  A beginner burned by gap-downs gets one example. Swap one gap-up (Case 2 or 5) for a second
  gap-down, ideally a gap-down acceptance/continuation to balance Case 3's rejection.
- "Acceptance"/"fill attempt" are defined in the signs list — good — but "opening range" is used
  before OPEN-03 teaches it; add a half-line gloss.

## Top fixes (priority order)
1. **EXIT-01**: remove/correct the non-existent 12:35 / 22,998 claim; fix stall-close sequence;
   un-swap Classic/Second case labels. Then re-review (74 → expected ~78).
2. **All**: stop Case 5 charts/markers spoiling the practice answer (truncate data at decision
   point or hide later markers until reveal).
3. **All**: add the five lessons to `sitemap.xml` and link them from `learn.html` shelves —
   currently orphaned.
4. **EXIT-02 Case 1**: narrate the opening ~370-point dip; **ENTRY-02 Case 5** and **ENTRY-01
   Case 3**: correct the two small price/time errors above.
5. **OPEN-02**: add a second gap-down case; **EXIT-02**: add a true partial-booking-cost case.
6. **All**: static fallback + alt text for cases 2–5; honest read time (~12 min); "Lesson X of Y"
   position; gloss leftover jargon (retest, slippage, structure, opening range).
7. **ENTRY-01/EXIT-01/EXIT-02**: replace five-case recounts with a counted sample base rate like
   ENTRY-02/OPEN-02, or label them plainly as "teaching count, not a base rate".
8. Longer term: real 1-minute zooms for cases 2–3 and fresher, non-recycled days across lessons
   are what would push Visual above 20.

## Verdict summary
Four lessons pass the 75 gate as drafts pending Satish's dictation; EXIT-01 is FIX at 74 solely
because of the data-accuracy and labelling issues above, all of which are small, specific edits.
Nothing in this batch is unsafe, copied, or synthetic — the foundation (real candles, simple
English, honest failure cases, SEBI-safe framing) is sound.

## Re-review after fixes (2026-12-11)
EXIT-01 re-scored **78/100 PASS** (UX 21, Visual 18, Clarity 16, Value 16, SEO 7; was 74).
Invented 12:35/22,998 removed (now 12:30 close 22,975), stall closes consecutive/exact,
case labels consistent, sitemap/learn.html linking, Case-5 blur, 12-min read time and
glossary verified present. LINE-02 (54,809 close by 11:30 + marker) and LINE-03
(11:50 low 55,450 text + marker) spot-checks also pass against candle data.
Full detail: `docs/reviews/2026-12-11-overnight-rereview-mom01-exit01.md`.
