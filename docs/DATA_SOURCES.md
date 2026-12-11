# Dalal Desk — Market Data Sources (1-minute hunt)

Checked 2026-12-11. Goal: real Nifty 50 / Bank Nifty 1-minute OHLC for
sessions >30 days old (SEBI education lag), ₹0 budget, for white
TradingView-style lesson charts. Rule kept throughout: **1m is never
fabricated from 5m** (5m may be aggregated *from* real 1m).

## Verdict in one paragraph

Real 1m history **is obtainable free**: the Upstox v3 historical-candle
endpoint answers without auth for index keys and goes back years. It is
now cached locally as a private research pool (113 sessions/index,
2026-06-01 → 2026-11-09) with a scenario scanner and chart builder on
top. **But** Upstox's current API Usage Policy allows that data for
private use only and explicitly forbids showing it on a website/app —
"Educational and paper trading platforms cannot show Upstox market data
to their users." So the pool may drive internal scenario discovery and
verification today, while **publishing raw 1m candles (chart-data JS) on
Dalal Desk needs written clarification from Upstox or a display-licensed
source**. Older Upstox community answers contradict the policy page
(see §1), so this is a clarification to request, not a settled "no"
forever — but until it is settled, do not push pool data or 1m
chart-data JS live. The existing public 5m Yahoo pipeline stays the
publishable fallback meanwhile (its own terms are also personal-use;
see §7 — same caution class, already live, flag for Satish/legal review).

## 1. Upstox public historical candle API — WORKS, terms restrict display

- Endpoint (tested live 2026-12-11, no auth header sent):
  `GET https://api.upstox.com/v3/historical-candle/{instrument_key}/minutes/1/{to_date}/{from_date}`
  with keys `NSE_INDEX|Nifty 50` and `NSE_INDEX|Nifty Bank`
  (URL-encoded). Note the unit is `minutes`, not `minute`.
  v2 (`/v2/historical-candle/{key}/1minute/{to}/{from}`) also exists;
  v3 is the current one.
- Response: `data.candles` = `[timestamp IST, open, high, low, close,
  volume, oi]`, newest first. Index volume/OI are 0.
- **375 candles/session**, 09:15–15:29 IST. The 15:29 candle carries the
  closing-auction print, so the last 1m close = official close
  (2026-10-12 last close 22,363.35 = the 22,363 prior close used in
  TRAP-01; Yahoo's flattened 5m close showed 22,316.85).
- **Range limit:** one calendar month per call works (21–23 sessions);
  a 3-month range returns HTTP 400 `UDAPI1148 Invalid date range`.
  Chunk by month and pace requests (~1s apart is plenty).
- **Depth probed:** 2026-09, 2026-11, 2026-01, 2025-06, 2024-06 and
  2022-06 all returned full 1m; 2020-06 returned an empty list. So
  history reaches at least mid-2022 — far more than lessons need.
- **Terms (the catch):** Upstox API Usage Policy
  (https://upstox.com/developer/api-documentation/api-usage-policy/,
  read 2026-12-11): "You need an Upstox account to use the APIs";
  fetch/store/keep long-term/backtest = yes **for your own private use
  only**; "Show market data to other users of your website, app or
  platform = No, whether the platform is free or paid"; "Educational
  and paper trading platforms cannot show Upstox market data to their
  users"; redistribution of raw data not allowed under any arrangement;
  no separate NSE/BSE licence needed for private use.
- **Conflicting older guidance:** Upstox community staff answers in
  2026 said derived analytics/charts for education are fine if the
  underlying candles are not reproduced, and one answer even said
  displaying read-only API data on a public website is fine. The
  current policy page is stricter and presumably newer. Treat the
  policy page as governing until Upstox confirms otherwise in writing
  (support@upstox.com / developer community; ask specifically about
  >30-day-old index candles drawn as annotated educational charts, and
  about monetised lessons later).
- Practical consequence: the endpoint working without auth does **not**
  make it a public data licence. Use = private research pool only.
  The pool directory is git-ignored so it cannot be pushed by accident.

## 2. Dhan charts API — auth + paid data plan, not usable at ₹0

- `POST https://api.dhan.co/v2/charts/intraday` without credentials
  returns HTTP 401 `DH-901` (tested 2026-12-11).
- Dhan splits Trading APIs (free) from Data APIs (historical candles,
  quotes, option chain): Data API needs an active data plan —
  ₹499/month or 25 F&O trades/month — plus client-id + access token.
  No budget → ruled out. Revisit only if Satish ever holds a Dhan
  account with an active plan; display terms would still need checking
  (broker data is normally personal-use, same class as Upstox).

## 3. Stooq — no usable Nifty intraday

- Stooq serves free CSV history mainly daily; intraday intervals exist
  for some symbols. Direct CSV probes for Nifty symbols on 2026-12-11
  returned a JavaScript browser-verification page, not data. No
  documented Nifty 50 / Bank Nifty 1m series found. Ruled out.

## 4. GitHub / Hugging Face open datasets — licence/provenance risk

- `YuktK86/india-index-options-1m` (Hugging Face, uploaded 2026-12-09):
  1m index spot parquet for NIFTY/BANKNIFTY/SENSEX (~2021–2026) +
  options, licence **CC BY-NC 4.0**, "educational use only, verify
  against official exchange data". Problems: brand-new, 0 downloads,
  provenance unstated (almost certainly scraped broker/exchange data
  the uploader may not have rights to relicense), and NC forbids the
  planned paid lessons later. Not chosen; at most a cross-check.
- GitHub repos found were daily-only datasets (e.g.
  aswinv90/indian-market-historical-data), replay tools with bundled
  CSVs of unclear origin/licence, or downloaders needing a Zerodha
  enctoken (personal account data — must not be redistributed, per
  blueprint §8). None is a clean, licensed 1m source.

## 5. finstack (PyPI) `india_intraday` — wrapper, not a source

- `fs.fetch("india_intraday", "NIFTY", start="5d", interval="5m")`
  aggregates other free sources (Yahoo/NSE/etc.) behind one call.
  It inherits those sources' limits and terms; examples use 5-day
  windows. It does not create a new right to old 1m data. Not needed
  now that Upstox answers directly; keep in mind as a convenience
  layer only.

## 6. NSE chart API — current session only, empty off-hours

- `https://www.nseindia.com/api/chart-databyindex?index=NIFTY%2050&indices=true`
  returned `{"closePrice":0,"grapthData":[],...}` when probed
  (2026-12-11 evening). It serves the live/last session chart, not
  dated history, and NSE website data terms restrict reuse. Not a
  historical source. (NSE bhavcopy/index EOD files remain useful to
  verify official daily OHLC/close for a chosen session.)

## 7. Yahoo Finance — current public pipeline, 5m only for old dates

- Already used by `tools/charts/build_lesson_charts.py`: 5m via
  `range=60d`. 1m for old dates confirmed unavailable: a dated 1m
  request for Oct 2026 returned HTTP 422 "1m data not available… The
  requested range must be within the last 30 days" (in practice ~7
  days at 1m). So Yahoo cannot supply >30-day-old 1m, ever.
- Yahoo terms are personal-use too; the existing lesson charts already
  rely on it. Same legal-review flag as Upstox, lower urgency only
  because it is the status quo. Do not expand Yahoo usage into raw
  data downloads/products.

## Integrity verification (2026-10-13, TRAP-01 session)

Upstox 1m for Nifty 2026-10-13 aggregated to 5m vs the existing Yahoo
file `assets/charts/data/trap01-2026-10-13-5m.csv` (25 buckets,
09:15–11:15):

- Prior close: Upstox prev-session last 1m close **22,363.35**
  (official close) vs lesson's 22,363 ✓ (Yahoo 5m showed 22,316.85).
- First 1m candle 09:15: O 22,364.15, H 22,374.20, **L 22,288.45**
  (wick ≈22,289 ✓), C 22,321.15; price closes back above prior close
  within minutes; first-5m close **22,436.95** (close-back ≈22,437 ✓).
- High by 10:05 ≈22,581 (lesson said ~22,571 by 10:05; 10:05 5m high
  22,572.85 — consistent).
- Aggregated-5m vs Yahoo-5m: max abs difference **3.1 pts** (09:15
  open tick sampling), mean bucket max-diff 0.38 pts, only 3 of 25
  buckets differ by >1 pt. The 1m data is real and consistent.
- Pool-wide: 42,070 candles/index, 113 sessions each, zero OHLC
  violations; every session has 375 candles except 2026-11-08
  (Sunday muhurat session, 70 candles — scanner skips short sessions
  by default; its close is still the correct prior close for 11-09).

## What was built

| File | Purpose |
|---|---|
| `tools/charts/fetch_pool.py` | Month-chunked Upstox 1m fetcher/cache; paced; stops on 403/429; writes 1m + derived 5m CSVs |
| `assets/charts/data/pool/{nifty,banknifty}-{1m,5m}.csv` | Private research pool: 2026-06-01 → 2026-11-09, 113 sessions/index, all >30 days old on 2026-12-11. **Git-ignored, do not publish** |
| `tools/charts/scan_scenarios.py` | Pattern scanner over the pool (below) |
| `tools/charts/build_scenario.py` | Scenario → chart-data JS in the exact lesson format |
| `.gitignore` | `assets/charts/data/pool/` added so raw pool data is never pushed |

Extend the pool (still private use; keep sessions >30 days old for
lessons): `python3 tools/charts/fetch_pool.py --from 2026-01-01 --to 2026-05-31`
(month chunks are cached; only missing months are fetched).

### Scanner — how builders call it

```bash
python3 tools/charts/scan_scenarios.py --list-patterns
python3 tools/charts/scan_scenarios.py --pattern hunt_reclaim_up --top 10
python3 tools/charts/scan_scenarios.py --pattern flat_open --index banknifty
python3 tools/charts/scan_scenarios.py --all --top 5 --json
python3 tools/charts/scan_scenarios.py --date 2026-10-13
```

Patterns: `gap_up`, `gap_down`, `flat_open`, `hunt_reclaim_up/down`,
`acceptance_above/below`, `round_reject`, `fake_breakout`,
`or_break_hold`, `sideways_chop`, `momentum_up/down`, `gap_fill`,
`gap_hold`. Each hit prints score, index, date, prior close, open,
gap %, day range %, close vs prior %, and one-line evidence. Scores
rank candidates; they are not probabilities. Candidate counts in the
current pool (both indices): acceptance_above 81, acceptance_below 74,
gap_up 71, gap_down 61, gap_fill 54, hunt_reclaim_up 37, flat_open 31,
hunt_reclaim_down 30, fake_breakout 30, momentum_up 29, momentum_down
20, or_break_hold 18, sideways_chop 4 (strict threshold), round_reject
118 (loose — eyeball before use). That is far more than the
5 scenarios/lesson standard needs; pick varied dates/indices and
include a failure example.

### Chart builder — how builders call it

```bash
python3 tools/charts/build_scenario.py --index nifty --date 2026-10-13 \
    --code trap01-s1 --timeframe 1 --zoom-end 10:45 \
    --mark "09:15|1 · Hunt: wick below prior close" \
    --mark "09:19|2 · Close back above" \
    --out assets/charts/data/trap01-s1-chart-data.js
# or a JSON spec list for all 5 scenarios of a lesson:
python3 tools/charts/build_scenario.py --spec scenarios.json
```

Output matches the existing `*-chart-data.js` shape consumed by
`js/lesson-chart.js` (`window.DALAL_CHART_DATA = {code,name,date,prev,
priorClose,extraLine,overview,zoom,dividerTime,marks}`; verified no
missing keys vs `trap01-chart-data.js`), plus additive `timeframe` and
`source` fields. Overview defaults to prev session 13:00 → day 11:20
at 5m (bigger picture); zoom defaults to 09:15–10:45 at `--timeframe`
(1 or 5). Prior close auto-comes from the pool's previous session.
Spec mode without per-entry `out` writes one
`window.DALAL_CHART_SCENARIOS = [...]` file.

Two integration notes for whoever wires lessons (not done here —
lesson HTML is owned by other workers):
1. `js/lesson-chart.js` legend hardcodes "· 5 · NSE" and "Real
   5-minute candles"; make it read `data.timeframe` before any 1m
   zoom is shown, or the label will lie.
2. Generated JS contains raw candles from the private pool — keep it
   local/review-only until the Upstox display question (§1) is
   resolved. For publishable lessons today, keep using the Yahoo 5m
   pipeline (`build_lesson_charts.py`), which can still produce
   5 scenarios/lesson at 5m using scanner-chosen dates inside Yahoo's
   60-day 5m window.

## Daily-capture design (only if a display-licensed source appears)

Not scheduled, per instructions. Sketch: a once-daily job after close
(≥16:00 IST) runs `fetch_pool.py --from <yesterday> --to <today>` for
both indices (one small call each, cached chunks skipped), appends to
the pool, and logs session candle counts (alert if ≠375 on a trading
day). Sessions become lesson-eligible 31 days after capture. This is
only worth automating with a source whose terms allow display;
Upstox history already reaches back years, so capture adds nothing
for private research.

## Open decisions for Satish

1. Ask Upstox in writing whether >30-day-old index candles drawn as
   annotated educational charts (free now, paid lessons later) are
   permitted, citing the policy page vs community answers. If yes,
   1m zooms can go live immediately with the builder above.
2. If no: options are (a) stay on Yahoo 5m for public lessons
   (status quo, own terms risk), (b) exchange-authorised vendor
   licence when revenue exists (blueprint §8), or (c) clearly
   labelled synthetic/recreated candles for 1m zooms. The scanner
   pool still picks the best real sessions either way.
