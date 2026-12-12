# Dalal Desk — Master Blueprint

> **This is the master plan file.** Before starting any Dalal Desk work, Edison reads this file, checks the Progress Tracker (§12), does the next step in order, and updates the tracker. Satish is the owner and final decision-maker. Nothing is published, pushed, or charged without Satish's approval.

Last updated: 2026-12-11 (night, overnight 20-lesson ship — all 20 review-passed ≥75) · Owner: Satish · Builder: Edison

---

## 1. Vision

Dalal Desk teaches **trading psychology through candles** — how human beings behave when money is at risk: fear, greed, hope, revenge, patience. Human behaviour is the same in every market and every country, so a user who learns to read psychology here can apply it to any index, stock, commodity, or market in the world.

- **Examples** come from Nifty and Bank Nifty (Sensex where useful), because that is where our source material and first audience are.
- **Concepts** are universal and written that way: "trapped buyers" is a human pattern, not an Indian pattern.
- **Audience:** the serious learner — complete beginner to experienced trader — who wants market understanding and growth, not tips.
- **Promise:** clarity. Every concept explained simply, shown visually, practised safely, and reviewed honestly — including when it fails.

## 2. Source material and how we use it

Primary study source: the Intraday Hunter YouTube channel (daily live index trades, evening plans, weekly/teaching sessions, Q&A), whose strength is participant psychology: who is trapped, where the crowd parks, what the prior close means.

Rules for using any source:
- Study **concepts and facts**; restate them in Dalal Desk's own words. Never copy transcripts, screenshots, thumbnails, or branding. Never imply endorsement.
- Screenshots/frames may be captured for internal study only. Published visuals are our own recreated charts with our own annotations.
- Every claim is checked: stated rule vs behaviour in live trades vs outcome. Contradictions and failures stay visible.
- Blog article text is Satish's dictation/voice. Edison prepares structure, visuals, and fact-checks; Satish approves final text.

## 3. Video organisation system

Full register: `docs/video-register.md` (one row per video, updated in batches).

### 3.1 Sort by type
| Type | What it is | Use in library |
|---|---|---|
| Teaching / Weekly | Concept explained calmly | Primary source for concept blogs |
| Evening Plan | Next-day branches, levels, trapped overnight crowd | Case-study setups |
| Morning Live Trade | Concept applied live, entries/exits/mistakes | Case-study outcomes, behaviour evidence |
| Q&A / Mindset | Fear, greed, patience, revenge trading | Mindset group, journal prompts |
| Other / Parked | Crypto, promos, repeats | Only if a concept is unique |

### 3.2 Sort by concept group (the library shelves)
1. **The Open** — gap-up, gap-down, flat open, runaway gap, opening rejection.
2. **Trapped Crowd** — trapped buyers/sellers, stop-loss hunting, short covering, long unwinding.
3. **Key Lines** — prior close, round numbers, support/resistance psychology.
4. **Momentum & Confusion** — fast vs slow tape, sideways confusion zone, cross-index divergence.
5. **Entry Timing** — early vs late, anticipation vs chasing, cost of confirmation.
6. **Exit & Booking** — normal target, booking on stall, greed control, light vs big profit booking.
7. **Risk & Survival** — invalidation, never average a loss, position size, expiry caution, daily loss limit.
8. **Mindset** — patience, revenge trading, overtrading, accepting WAIT days, journaling.

### 3.3 Concept codes
Every concept gets a stable code (OPEN-01, TRAP-01, LINE-01, MOM-01, ENTRY-01, EXIT-01, RISK-01, MIND-01 …). Blog, checklist, journal, replay trainer, and tools all link by code, so the whole site speaks one language.

### 3.4 Reading workflow (per batch)
1. Catalogue titles/dates/types in the register.
2. Read transcripts/captions (Hindi/Hinglish understood); transcribe audio where captions are missing.
3. Extract concept records: definition, conditions, candle signs, who is trapped, invalidation, common mistake, source timestamps (internal only).
4. Deduplicate into canonical concepts; attach best examples and one failure example.
5. Satish reviews the concept brief; only then does it become a blog.

## 4. From videos to blog (the recipe)

**One blog = one concept.** Typical inputs: 1 teaching video + 2–4 evening/live examples (including a failure) + our own historical chart frames + Satish's dictation. Roughly 3–5 videos merge into one strong blog; the full catalogue becomes ~30–45 deep concept blogs.

Standard blog structure (same for every concept):
1. The concept in one line.
2. What retail traders are thinking (the psychology).
3. How to recognise it on candles (annotated frames).
4. The story in time: setup (T) → T+10 min → T+50 min, psychology shifting at each step.
5. When it works / when it fails (invalidation).
6. Practice exercise (pause-and-predict replay).
7. Checklist + journal prompt, linked by concept code.
8. Risk/education disclaimer.

Examples use market data older than 30 days or clearly synthetic candles (SEBI education lag, §9).

## 5. Website architecture

| Area | Purpose | Key pages/tools |
|---|---|---|
| **Learn** | Concept library by group; beginner → advanced path; search by situation ("gap-up day", "sideways market") | Library index, concept blogs, glossary |
| **Practise** | Safe repetition | Replay trainer (historical sessions), paper-trade simulator, options lab, payoff/chain explainers |
| **Daily Routine** | Habit loop | Market Desk: delayed charts, Today's 3-Check, practice checklist, journal |
| **Review** | Growth | Weekly self-review: most-broken rule, concept to revisit, streaks |
| **Portfolio** | Honest tracking | Manual/CSV portfolio tracker (no fake live prices) |

Design rules: clarity-first, mobile-first, simple English, every blog ends at a tool, every tool links back to a concept. No page may look like a tip sheet.

## 6. User journey (beginner → experienced)

1. **Beginner:** Start Here path — candles, prior close, gap, trapped crowd basics; checklist from day one; paper practice only.
2. **Intermediate:** full concept groups in order; replay trainer scoring; journal analytics; expiry and OI concepts.
3. **Experienced:** case-study library, failure analysis, scenario classification, weekly review discipline, advanced psychology (divergence, profit-booking types).
Progress is measured by process quality (checklist followed, invalidation respected), never by promised profit.

## 7. Tools roadmap

- **Done/local:** Market Desk (delayed TradingView charts, 3-Check, practice checklist, payoff simulator, sample option chain), portfolio CSV.
- **Next:** concept library pages; replay trainer v1 (historical sessions 30+ days old, candles revealed one by one, virtual capital, auto-journal, concept tags); journal weekly review.
- **Later:** manual-input scenario classifier (user types levels from own broker app; engine classifies pattern type for learning; no data licence needed).
- **Only with revenue + legal review:** live-price paper trading (licensed data vendor), accounts/payments, any live prediction product (SEBI registration territory).

## 8. Data roadmap

- **Now (₹0):** delayed chart embeds, historical/synthetic examples, manual/CSV inputs, sample option chains clearly labelled.
- **Personal later:** Satish's own Zerodha/Kite MCP for his personal journaling/analysis only. Broker API data must never be redistributed to website visitors.
- **Public live later:** exchange-authorised data vendor licence + backend; decide only when traffic/revenue justify cost. NSE licence prices checked 2026-12-11 are far beyond current budget.

## 9. Compliance guardrails (SEBI) — design constraints

Not legal advice; get professional review before any live/paid feature.
- Unregistered = investor education only: no security recommendations, no return/performance claims, education must not cover advice.
- Education examples: market price data with ≥30-day lag; do not indicate future price of a named security.
- Live directional prediction = research/advice territory: requires SEBI Research Analyst registration (or registered partner), disclosures, record-keeping. A disclaimer alone is not protection.
- No assured-return language, no profit-screenshot marketing, disclose sponsorships/affiliations, keep content audit trail.
- Copyright: original words and visuals only (§2).

## 10. Monetisation (later, not now)

- **Free forever:** concept basics, checklist, 3-Check, sample tools, selected case studies. Builds trust and traffic.
- **Paid later:** full case-study library, replay trainer with scoring, paper simulator, journal analytics, structured course path.
- **Never sold:** tips, calls, guaranteed returns, unregistered live prediction.
- Pricing decided after traffic exists (market reference ~₹299/month for paper-trading tools). No paid service is bought for Dalal Desk without flagging cost to Satish first; current budget is ₹0.

## 11. Roles and working rules

- **Satish:** vision, dictation/voice, approvals, final decisions, community face.
- **Edison:** catalogue, extraction, fact-checking, visuals, tools, website, testing, publishing after approval, updating this blueprint's tracker.
- Read this file before Dalal Desk work; follow phases in order; report progress against the tracker; flag cost/compliance issues before acting.

## 12. Progress tracker

| # | Step | Status | Notes |
|---|---|---|---|
| 1 | Site redesign live | Done 2026-12-11 | Commit 91d5cfe |
| 2 | Market Desk free build (charts, 3-Check, options lab, CSV) | Live 2026-12-11 | Premium dark design; delayed/sample labels retained |
| 3 | Practice checklist on Market Desk | Live 2026-12-11 | 24 items, browser-saved; homepage dashboard reads real checklist/3-Check data |
| 4 | Master blueprint (this file) | Done 2026-12-11 | In repo `docs/` |
| 5 | Video register — initial catalogue | Done 2026-12-11 (79 videos) | `docs/video-register.md`; channel ≈1,642 videos, full enumeration continues in ~100-title batches, teaching first |
| 6 | Teaching videos → concept records | 20 concept records done 2026-12-11 (night) | `docs/concepts/` now holds one record per concept for all 20 lessons: TRAP-01, OPEN-01, LINE-01 (earlier 2026-12-11, from public transcripts read; SL series 8/9 members-only, not read) plus 17 new records created overnight — OPEN-02, OPEN-03, TRAP-02, TRAP-03, LINE-02, LINE-03, MOM-01, MOM-02, ENTRY-01, ENTRY-02, EXIT-01, EXIT-02, RISK-01, RISK-02, MIND-01, MIND-02, MIND-03. Each record states its source status honestly (several new records have no transcript read yet; entry-timing core videos are members-only). Video enumeration/transcript batches continue; see `docs/video-register.md` code-collision remap note |
| 7 | Sample concept blog + case study | Superseded by row 8 (20 drafts) | TRAP-01 + OPEN-01 + LINE-01 first went live for review 2026-12-11 with honest draft badge; overnight they were rebuilt to the 5-scenario standard alongside 17 new lessons. Satish's final dictation still pending for all 20 |
| 8 | Concept library + concept blogs | Done — 20 draft lessons built, integrated, review-passed and shipped 2026-12-11 (night, Satish pre-approved push) | Overnight build: 20 draft lessons in `blog/` (Open 3 · Trapped 3 · Key Lines 3 · Momentum 2 · Entry 2 · Exit 2 · Risk 2 · Mindset 3), each to the 5-scenario standard (bigger-picture prev-day + current-day overview, works cases, failure case, lookalike/practice), simple English, own charts from real historical data. Integration done: `learn.html` links all 20 from their shelves with draft badges and true counts, situation chips link direct to lessons, start-here path updated; `blog.html` lists all 20 grouped by shelf + 2 foundation reads; `sitemap.xml` carries all 20 lesson URLs. Internal-link check passed (see decision log). Review gate passed for all 20 (row 12); next gate before final is Satish dictation (draft badge stays until then) |
| 9 | Replay trainer v1 | Pending | Historical sessions, paper orders, journal |
| 10 | Daily routine polish (tags, weekly review) | Pending | |
| 11 | Monetisation/accounts/live-data decisions | Later | Only with traffic, revenue, legal review |
| 12 | Review gate for the 20 overnight lessons | Done 2026-12-11 (night) — all 20 PASS (≥75) | Every lesson scored as a real user with `docs/LESSON_REVIEW_RUBRIC.md` (UX 25 · Visual 25 · Clarity 20 · Fitness 20 · SEO 10). Pass ≥75; 70–74 fix + re-review; <70 rewrite. Scores in the table below (detail in `docs/reviews/2026-12-11-overnight-review-g1.md` … `g4.md` + re-review of MOM-01/EXIT-01, both raised from 74 to PASS after fixes). Some scores pre-date final polish fixes, which only improved them. No lesson is called final, and the draft badge stays, until Satish's dictation lands |
| 13 | Real 1-minute candle source | Finding recorded 2026-12-11 (night); decision pending | Upstox 1m history is technically obtainable free and cached as a private research pool, but Upstox display terms block showing it on the website (see decision log + `docs/DATA_SOURCES.md`). Public lessons stay on the Yahoo 5m pipeline meanwhile. Action: ask Upstox for written permission before any 1m chart goes live |

## 13. Decision log

- 2026-12-11: Free route chosen (no NSE licence budget). Delayed embeds + historical examples + manual/CSV.
- 2026-12-11: Psychology-first positioning; universal concepts, Nifty/Bank Nifty examples.
- 2026-12-11: Original visuals only; no copied screenshots/transcripts.
- 2026-12-11: Premium dark design approved by Satish and pushed live (homepage dashboard + all inner pages); homepage stats/dashboard use only true/real browser data.
- 2026-12-11: Live prediction deferred behind SEBI registration/legal review; education + replay first.
- 2026-12-11: Satish approved the premium design and gave full freedom to rebuild from scratch to compete in the Indian market: old first-version blog/articles may be redesigned, absorbed into concept lessons, or removed if they obstruct the plan (git history preserves them). Priority now: extract knowledge from the Intraday Hunter catalogue into the concept library.
- 2026-12-11: Satish asked for draft lessons to be made live so he can see how they look; drafts carry an honest draft badge until his final dictation.
- 2026-12-11: Quality gate (Satish): every lesson is reviewed as a real user with docs/LESSON_REVIEW_RUBRIC.md — UX & control 25, visual understanding 25, concept clarity 20, market fitness/value 20, SEO 10. Pass >=75; 70-74 fix and re-review; <70 rewrite. Lessons must show REAL historical Nifty/Bank Nifty candles (>30 days old, own annotated charts from data, labelled index/date/timeframe/source), not demo candles and never copied video screenshots/transcripts. User must feel in control: breadcrumb, path position, contents, prev/next, summary box.
- 2026-12-11: Chart standard (Satish): lesson charts must look like the real trading screen — white background, previous-day candles + current session, zoom of the open, user can drag/zoom/crosshair. Route: TradingView Lightweight Charts open-source library (Apache-2.0, vendored locally with licence) fed with our real historical OHLC data; TradingView itself is not open source and neither TradingView nor YouTube video screenshots are used. Static white chart image kept as fallback. Yahoo 1m lookback is 7 days, so >30-day zoom is real 5m (never fabricated 1m).
- 2026-12-11 night: Lesson standard v2 (Satish): reader may be new/frustrated/losing hope — very simple easy English, short sentences, encouraging. Every concept gets at least 5 chart scenarios: (1) bigger picture previous day + current day overview, (2-3) works cases low-range zoom, (4) failure case, (5) lookalike + practice case. Zoom scenarios ideally real 1-minute candles (index/option traders + source videos use 1m); hunt for legitimate free 1m source for >30-day sessions, never fabricate. Satish pre-approved overnight build/push and asked for at least 20 lesson blocks; review gate >=75 still non-negotiable.

- 2026-12-11 night: **Overnight 20-blog build + integration.** Satish pre-approved the overnight build and asked for at least 20 lesson blocks. Built: 20 draft lessons (OPEN-01/02/03, TRAP-01/02/03, LINE-01/02/03, MOM-01/02, ENTRY-01/02, EXIT-01/02, RISK-01/02, MIND-01/02/03) with 17 new concept records in `docs/concepts/`, integrated into `learn.html` (all 20 linked from correct shelves, honest draft badges, true counts, situation chips direct to lessons, start-here path updated), `blog.html` (all 20 grouped by shelf + 2 foundation reads) and `sitemap.xml` (all 20 lesson URLs). Integration step did **not** push and did not edit lesson files. Internal links verified by script (all resolve, anchors included); HTML/XML parse clean.
- 2026-12-11 night: **5-scenario standard applied to all 20.** Every concept: (1) bigger-picture previous-day + current-day overview, (2–3) works cases as low-range zooms, (4) failure case, (5) lookalike + practice case; very simple English for a new/frustrated reader; base-rate honesty (probability, not promise). Zoom timeframe is real 5m in public lessons until the 1m display question below is settled — 1m is never fabricated from 5m.
- 2026-12-11 night: **1-minute data finding (full detail `docs/DATA_SOURCES.md`).** Real Nifty/Bank Nifty 1m history for >30-day-old sessions is technically obtainable free via the Upstox v3 historical-candle endpoint (375 candles/session, back to at least mid-2022) and is cached locally as a **private research pool only** (git-ignored; scenario discovery/verification). **Blocker:** Upstox's current API Usage Policy allows private use only and explicitly forbids showing the data on a website/app ("Educational and paper trading platforms cannot show Upstox market data to their users"); older community answers contradict the policy page, so this needs clarification, not assumption. **Publishable route today:** the existing Yahoo Finance 5m pipeline (5 scenarios/lesson at real 5m; Yahoo terms are personal-use too — same caution class, flagged for Satish/legal review; do not expand into raw-data products). **Next action:** ask Upstox in writing (support@upstox.com / developer community) whether >30-day-old index candles drawn as annotated educational charts — free now, paid lessons later — are permitted. Until written permission exists, no Upstox pool data or 1m chart-data JS goes live.
- 2026-12-11 night: **Review gate passed — all 20 lessons ≥75.** All 20 overnight lessons were scored fresh under `docs/LESSON_REVIEW_RUBRIC.md` (see table below; full reviews in `docs/reviews/`). MOM-01 and EXIT-01 first scored 74 (fix), were fixed and re-reviewed to 80 and 78 PASS. Some scores pre-date final polish fixes, which only improved them. Draft badges stay until Satish's final dictation lands. Satish pre-approved the overnight push; shipped 2026-12-11 night.

#### Review-gate scores (overnight 20 — all PASS, 2026-12-11 night)

Gate: pass ≥75 · 70–74 fix + re-review · <70 rewrite. MOM-01/EXIT-01 totals are post-fix re-review scores (were 74). Some scores pre-date final polish fixes, which only improved them.

| Lesson | UX /25 | Visual /25 | Clarity /20 | Fitness /20 | SEO /10 | Total | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| OPEN-01 Flat opening | 21 | 17 | 17 | 16 | 8 | **79** | PASS (≥75) |
| OPEN-02 Gap up / gap down | 21 | 19 | 17 | 16 | 7 | **80** | PASS (≥75) |
| OPEN-03 Opening range | 22 | 19 | 18 | 18 | 7 | **84** | PASS (≥75) |
| TRAP-01 Stop-loss hunting | 21 | 19 | 17 | 16 | 8 | **81** | PASS (≥75) |
| TRAP-02 Trapped at round numbers | 22 | 20 | 17 | 16 | 7 | **82** | PASS (≥75) |
| TRAP-03 Fake breakout | 22 | 19 | 18 | 16 | 7 | **82** | PASS (≥75) |
| LINE-01 Prior close | 21 | 18 | 17 | 16 | 8 | **80** | PASS (≥75) |
| LINE-02 Round numbers | 22 | 18 | 16 | 15 | 7 | **78** | PASS (≥75) |
| LINE-03 Support/resistance crowd zones | 22 | 17 | 17 | 15 | 7 | **78** | PASS (≥75) |
| MOM-01 Momentum vs confusion | 21 | 18 | 16 | 17 | 8 | **80** | PASS (≥75) |
| MOM-02 Sideways chop | 20 | 17 | 18 | 17 | 5 | **77** | PASS (≥75) |
| ENTRY-01 Early vs late entry | 21 | 19 | 16 | 15 | 6 | **77** | PASS (≥75) |
| ENTRY-02 First-candle entry | 21 | 19 | 16 | 16 | 7 | **79** | PASS (≥75) |
| EXIT-01 Booking & holding | 21 | 18 | 16 | 16 | 7 | **78** | PASS (≥75) |
| EXIT-02 Partial booking | 21 | 18 | 16 | 17 | 7 | **79** | PASS (≥75) |
| RISK-01 Position size & survival | 21 | 20 | 17 | 17 | 6 | **81** | PASS (≥75) |
| RISK-02 Daily loss limit | 21 | 20 | 18 | 18 | 6 | **83** | PASS (≥75) |
| MIND-01 Revenge & recovery | 21 | 21 | 18 | 18 | 6 | **84** | PASS (≥75) |
| MIND-02 FOMO | 21 | 21 | 18 | 18 | 6 | **84** | PASS (≥75) |
| MIND-03 Journal & review | 21 | 20 | 17 | 18 | 6 | **82** | PASS (≥75) |

- 2026-12-11 night: **Mobile-first is the primary design target** (Satish: maximum users are mobile). Reusable skill `dalal-desk-mobile-ux` created; site-wide mobile layer `css/mobile.css` loaded last on all 40 pages: fixed bottom thumb nav (Home/Learn/Market/Portfolio/Tools, safe-area, active state) replaces top links on phones, 16px+ inputs, 44px+ targets, tables scroll internally, white charts 320-340px with vertical page scroll never trapped (vertTouchDrag off), lazy chart init, deferred scripts, PWA-lite manifest/icons. Mobile review gate >=85 added to rubric.
