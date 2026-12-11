# Dalal Desk — Master Blueprint

> **This is the master plan file.** Before starting any Dalal Desk work, Edison reads this file, checks the Progress Tracker (§12), does the next step in order, and updates the tracker. Satish is the owner and final decision-maker. Nothing is published, pushed, or charged without Satish's approval.

Last updated: 2026-12-11 · Owner: Satish · Builder: Edison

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
| 6 | First 10 teaching videos → concept records | In progress 2026-12-11 | TRAP-01 drafted (SL series: 8/9 members-only, 1 public transcript read, 'is there fuel?' added); OPEN-01 flat opening drafted 2026-12-11 from 4 public transcripts read (opening candle, opening/closing price, gap fill, psychology levels); LINE-01 prior close drafted 2026-12-11 from 6 public transcripts read (previous-day strategy, opening/closing price EN+Hindi, psychology levels, gap fill, SL-hunting chart); entry-timing videos members-only (not read) |
| 7 | One sample concept blog + case study | Draft live for review 2026-12-11 | Satish asked to see drafts live: TRAP-01 + OPEN-01 + LINE-01 published with honest 'Draft lesson — Satish's final dictation coming' badge, linked from learn.html/blog.html/homepage; final dictation still pending |
| 8 | Concept library pages + first 8–10 blogs | Library live 2026-12-11 | `learn.html` (8 shelves, situation chips, start-here path, honest concept status) + `blog.html` lessons index pushed live; navigation unified site-wide (Dashboard | Learn | Market Desk | Portfolio | Tools); 3 draft lessons live for review 2026-12-11 (TRAP-01, OPEN-01, LINE-01) awaiting Satish dictation; rest still to write |
| 9 | Replay trainer v1 | Pending | Historical sessions, paper orders, journal |
| 10 | Daily routine polish (tags, weekly review) | Pending | |
| 11 | Monetisation/accounts/live-data decisions | Later | Only with traffic, revenue, legal review |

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
