#!/usr/bin/env python3
"""Publishable lesson scenario charts from Yahoo Finance 5-minute data.

This is the PUBLISHABLE route (status quo on the site). The Upstox 1m pool
(tools/charts/build_scenario.py) is internal research only: its policy
forbids website display, so never publish pool data or chart JS derived
from it (see docs/DATA_SOURCES.md). Use the pool/scanner to *choose*
sessions, then build the public chart here at honest 5m. 1m is never
fabricated from 5m.

Cache: assets/charts/data/yahoo-{nifty,banknifty}-5m.csv
  (committable, like the existing *-5m.csv lesson files)
Fetch: Yahoo `range=60d&interval=5m` (one call per index). Dated
  period1/period2 requests are rejected beyond the last 60 *calendar*
  days (HTTP 422), while range=60d returns ~60 *trading* days, so we
  fetch range=60d and filter to the requested window. As of 2026-12-11
  the cached window 2026-10-01..2026-11-10 holds 26 sessions/index,
  2026-10-01..2026-11-09 (no 2026-11-10 session; 2026-10-15 has 73
  bars, the rest 75). Sessions must be >30 days old to publish
  (SEBI education lag); the builder refuses newer dates unless
  --allow-recent is passed for local testing only.

Output: chart-data JS in the exact shape lessons use, consumed by
js/lesson-chart.js:
  single  -> window.DALAL_CHART_DATA = {code,name,date,prev,priorClose,
             extraLine,overview,zoom,dividerTime,marks,timeframe:5,
             source:"Yahoo Finance",symbol,mode}
  spec    -> window.DALAL_CHART_SCENARIOS = [ {...}, {...} ]
             (entries with their own "out" get single-scenario files)
Times are epoch+19800 so the library's UTC axis reads IST wall time.

Views:
  overview = previous session from --prev-from (default 13:00) +
             scenario day 09:15..--overview-end (default 11:15,
             inclusive bar start) -- the bigger picture (chart 1).
  zoom     = scenario day --zoom-start (default 09:15)..--zoom-end
             (default 10:45, inclusive) -- low-range explanatory chart.
  --mode both|zoom|overview (default both). Lesson standard: chart 1
  both, charts 2-5 zoom. Zoom-only payloads carry overview: [] and
  dividerTime: null; lesson-chart.js then shows no Overview button.

Prior close: --prior-close override wins. Default is the previous
cached session's last 5m close (the 15:25 bar carries the closing
auction print, e.g. 2026-10-12 last close 22363.35 = official close).
Override it when the previous session is missing from Yahoo (e.g. the
2026-11-08 muhurat session is absent, so 2026-11-09 needs an override)
or when an official close is known to differ. The builder warns when
the previous cached session is >4 calendar days before the scenario.

Examples:
  # refresh / rebuild the cache (also verifies vs the trap01 CSV)
  python3 tools/charts/build_scenario_yahoo.py --fetch
  python3 tools/charts/build_scenario_yahoo.py --fetch \
      --from 2026-10-01 --to 2026-11-10

  # one scenario (chart 1 of a lesson: overview + zoom)
  python3 tools/charts/build_scenario_yahoo.py --index nifty \
      --date 2026-10-13 --code trap01-s1 --mode both --zoom-end 10:45 \
      --prior-close 22363 \
      --mark "09:15|1 · Hunt: wick below prior close" \
      --mark "10:05|3 · +50 min: reversal runs" \
      --out assets/charts/data/trap01-s1-chart-data.js

  # zoom-only scenario with an extra line
  python3 tools/charts/build_scenario_yahoo.py --index banknifty \
      --date 2026-10-23 --code demo-s2 --mode zoom --zoom-end 11:00 \
      --extra-line "54500|Round level 54,500" \
      --mark "09:30|Close below the line"

  # all 5 scenarios of a lesson from one spec file (recommended)
  python3 tools/charts/build_scenario_yahoo.py --spec scenarios.json \
      --out assets/charts/data/trap01-scenarios.js
  # scenarios.json: a list, or {"out": "...", "scenarios": [ ... ]}
  # each entry: {"index":"nifty","date":"2026-10-13","code":"trap01-s1",
  #   "mode":"both","zoom_end":"10:45","prior_close":22363,
  #   "marks":[["09:15","1 · Hunt"],["10:05","3 · Reversal runs"]],
  #   "extra_line":[22500,"Round 22,500"]}
  # marks may also be {"time":"09:15","text":"...","position":"below"}.
  # In the page: <div data-chart-id="trap01-s1"></div> etc.
  # (see docs/LESSON_TEMPLATE.md)
"""
import argparse, csv, datetime, json, os, sys, urllib.request
from collections import defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_DIR = os.path.join(ROOT, "assets", "charts", "data")
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
NAMES = {"nifty": "NIFTY 50", "banknifty": "NIFTY BANK"}
SYMBOLS = {"nifty": "^NSEI", "banknifty": "^NSEBANK"}
DEFAULT_FROM, DEFAULT_TO = "2026-10-01", "2026-11-10"


def cache_path(idx):
    return os.path.join(DATA_DIR, f"yahoo-{idx}-5m.csv")


# ---------------------------------------------------------------- fetch
def fetch_index(idx, date_from, date_to):
    symbol = SYMBOLS[idx].replace("^", "%5E")
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
           "?range=60d&interval=5m&includePrePost=false")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    result = payload["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    rows = {}
    for i, t in enumerate(result.get("timestamp") or []):
        if quote["open"][i] is None:
            continue
        dt = datetime.datetime.fromtimestamp(t, IST)
        if not (date_from <= dt.strftime("%Y-%m-%d") <= date_to):
            continue
        row = dict(dt=dt, o=quote["open"][i], h=quote["high"][i],
                   l=quote["low"][i], c=quote["close"][i])
        if not (row["l"] <= min(row["o"], row["c"]) <=
                max(row["o"], row["c"]) <= row["h"]):
            sys.exit(f"OHLC violation {idx} {dt}: {row}")
        rows[dt] = row
    return [rows[k] for k in sorted(rows)]


def write_cache(idx, rows):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(cache_path(idx), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["datetime_ist", "open", "high", "low", "close"])
        for r in rows:
            w.writerow([r["dt"].isoformat(), round(r["o"], 2),
                        round(r["h"], 2), round(r["l"], 2), round(r["c"], 2)])
    sessions = defaultdict(int)
    for r in rows:
        sessions[r["dt"].strftime("%Y-%m-%d")] += 1
    days = sorted(sessions)
    short = {d: n for d, n in sessions.items() if n != 75}
    print(f"{idx}: {len(rows)} bars, {len(days)} sessions "
          f"{days[0]}..{days[-1]} -> {cache_path(idx)}"
          + (f"  (non-75-bar sessions: {short})" if short else ""))
    return days


def verify_trap01():
    """Compare cached Nifty vs the existing published trap01 CSV."""
    trap = os.path.join(DATA_DIR, "trap01-2026-10-13-5m.csv")
    if not os.path.exists(trap) or not os.path.exists(cache_path("nifty")):
        print("trap01 verify: skipped (file missing)")
        return
    cache = {}
    with open(cache_path("nifty")) as f:
        for r in csv.DictReader(f):
            cache[r["datetime_ist"][:16]] = r
    checked, worst = 0, 0.0
    with open(trap) as f:
        for r in csv.DictReader(f):
            key = r["datetime_ist"][:16]
            if key not in cache:
                continue
            checked += 1
            for field in ("open", "high", "low", "close"):
                worst = max(worst, abs(float(r[field]) -
                                       float(cache[key][field])))
    print(f"trap01 verify: {checked} overlapping bars vs "
          f"trap01-2026-10-13-5m.csv, max abs diff {worst:.4f} pts")


def do_fetch(date_from, date_to):
    for idx in ("nifty", "banknifty"):
        rows = fetch_index(idx, date_from, date_to)
        if not rows:
            sys.exit(f"{idx}: Yahoo returned no bars in "
                     f"{date_from}..{date_to} (range=60d window moved?)")
        write_cache(idx, rows)
    verify_trap01()


# ---------------------------------------------------------------- build
def load_sessions(idx):
    path = cache_path(idx)
    if not os.path.exists(path):
        sys.exit(f"cache missing: {path} "
                 "(run: python3 tools/charts/build_scenario_yahoo.py --fetch)")
    sessions = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f):
            dt = datetime.datetime.fromisoformat(r["datetime_ist"])
            sessions[r["datetime_ist"][:10]].append(
                dict(dt=dt, o=float(r["open"]), h=float(r["high"]),
                     l=float(r["low"]), c=float(r["close"])))
    return {d: sorted(v, key=lambda r: r["dt"]) for d, v in sessions.items()}


def jsrows(rows):
    return [dict(time=int(r["dt"].timestamp()) + 19800,
                 open=round(r["o"], 2), high=round(r["h"], 2),
                 low=round(r["l"], 2), close=round(r["c"], 2)) for r in rows]


def build(spec, allow_recent=False):
    idx, date = spec["index"], spec["date"]
    if idx not in NAMES:
        sys.exit(f"index must be nifty|banknifty, got {idx!r}")
    mode = spec.get("mode", "both")
    if mode not in ("both", "zoom", "overview"):
        sys.exit(f"{spec.get('code', date)}: mode must be both|zoom|overview")
    age = (datetime.date.today() -
           datetime.date.fromisoformat(date)).days
    if age <= 30 and not allow_recent:
        sys.exit(f"{date} is only {age} days old; publishable sessions "
                 "must be >30 days old (use --allow-recent for local "
                 "testing only, never publish)")
    sessions = load_sessions(idx)
    if date not in sessions:
        sys.exit(f"{idx} {date} not in Yahoo cache "
                 f"({min(sessions)}..{max(sessions)}, "
                 f"{len(sessions)} sessions); refetch or pick another date")
    dates = sorted(sessions)
    pos = dates.index(date)
    prev = spec.get("prev") or (dates[pos - 1] if pos > 0 else None)
    if prev and prev not in sessions:
        sys.exit(f"prev session {prev} not in {idx} cache")
    if mode in ("both", "overview") and not prev:
        sys.exit(f"{date}: no previous session in cache for overview; "
                 "use --mode zoom or widen the fetch window")
    if spec.get("prior_close") is not None:
        prior_close = spec["prior_close"]
    elif prev:
        prior_close = round(sessions[prev][-1]["c"], 2)
        gap = (datetime.date.fromisoformat(date) -
               datetime.date.fromisoformat(prev)).days
        if date == "2026-11-09":
            # Yahoo cache misses the 2026-11-08 muhurat session, so the
            # auto prior close (2026-11-06 close) is not the official one.
            print(f"WARNING {spec.get('code', date)}: 2026-11-09 auto "
                  "prior close comes from 2026-11-06; the 2026-11-08 "
                  "muhurat session is missing from Yahoo -- pass "
                  "--prior-close with the official close",
                  file=sys.stderr)
        elif gap > 4:
            print(f"WARNING {spec.get('code', date)}: previous cached "
                  f"session {prev} is {gap} calendar days before {date}; "
                  "a holiday/muhurat session may be missing from Yahoo "
                  "-- verify prior close and pass --prior-close",
                  file=sys.stderr)
    else:
        sys.exit(f"{date}: no previous session; pass --prior-close")
    zoom_start = spec.get("zoom_start", "09:15")
    zoom_end = spec.get("zoom_end", "10:45")
    overview, divider = [], None
    if mode in ("both", "overview"):
        prev_part = [r for r in sessions[prev]
                     if r["dt"].strftime("%H:%M") >=
                     spec.get("prev_from", "13:00")]
        cur_part = [r for r in sessions[date]
                    if r["dt"].strftime("%H:%M") <=
                    spec.get("overview_end", "11:15")]
        if not prev_part or not cur_part:
            sys.exit(f"{date}: empty overview part "
                     f"(prev {len(prev_part)}, today {len(cur_part)})")
        overview = jsrows(prev_part + cur_part)
        divider = int(cur_part[0]["dt"].timestamp()) + 19800
    zoom = []
    if mode in ("both", "zoom"):
        zoom_rows = [r for r in sessions[date]
                     if zoom_start <= r["dt"].strftime("%H:%M") <= zoom_end]
        if not zoom_rows:
            sys.exit(f"{date}: no zoom bars {zoom_start}..{zoom_end}")
        zoom = jsrows(zoom_rows)
    marks = []
    for mark in spec.get("marks", []):
        if isinstance(mark, dict):
            when, text = mark["time"], mark["text"]
            position = mark.get("position")
        else:
            when, text, position = mark[0], mark[1], None
        hh, mm = int(when[:2]), int(when[3:5]) // 5 * 5  # snap to 5m grid
        dt = datetime.datetime.fromisoformat(
            f"{date}T{hh:02d}:{mm:02d}:00").replace(tzinfo=IST)
        entry = dict(time=int(dt.timestamp()) + 19800, text=text)
        if position in ("aboveBar", "belowBar"):
            entry["position"] = position
        marks.append(entry)
    extra = spec.get("extra_line")
    return dict(
        code=spec.get("code", f"{idx}-{date}"), name=NAMES[idx], date=date,
        prev=prev, priorClose=prior_close, timeframe=5,
        source="Yahoo Finance", symbol=SYMBOLS[idx], mode=mode,
        extraLine=(dict(price=extra[0], title=extra[1]) if extra else None),
        overview=overview, zoom=zoom, dividerTime=divider, marks=marks)


def write_js(payloads, out, single):
    out = out if os.path.isabs(out) else os.path.join(ROOT, out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    var = "DALAL_CHART_DATA" if single else "DALAL_CHART_SCENARIOS"
    body = payloads[0] if single else payloads
    with open(out, "w") as f:
        f.write(f"window.{var} = " + json.dumps(body) + ";\n")
    for p in payloads:
        print(p["code"], p["name"], p["date"], f"mode={p['mode']}",
              f"overview={len(p['overview'])} zoom={len(p['zoom'])}",
              f"priorClose={p['priorClose']}", "->", out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fetch", action="store_true",
                    help="fetch Yahoo 5m and rebuild the CSV cache")
    ap.add_argument("--from", dest="date_from", default=DEFAULT_FROM)
    ap.add_argument("--to", dest="date_to", default=DEFAULT_TO)
    ap.add_argument("--index", choices=["nifty", "banknifty"])
    ap.add_argument("--date")
    ap.add_argument("--code")
    ap.add_argument("--mode", choices=["both", "zoom", "overview"],
                    default="both")
    ap.add_argument("--zoom-start", default="09:15")
    ap.add_argument("--zoom-end", default="10:45")
    ap.add_argument("--overview-end", default="11:15",
                    help="inclusive last bar start HH:MM, scenario day")
    ap.add_argument("--prev-from", default="13:00")
    ap.add_argument("--prev", help="previous session date override")
    ap.add_argument("--prior-close", type=float)
    ap.add_argument("--extra-line", help='"54500|Round level 54,500"')
    ap.add_argument("--mark", action="append", default=[],
                    help='"09:15|label" (repeatable)')
    ap.add_argument("--spec", help="JSON list of scenario specs, or "
                    '{"out": ..., "scenarios": [...]}')
    ap.add_argument("--allow-recent", action="store_true",
                    help="local testing only: allow sessions <=30 days old")
    ap.add_argument("--out")
    args = ap.parse_args()

    if args.fetch:
        do_fetch(args.date_from, args.date_to)
        if not (args.spec or args.date):
            return
    if args.spec:
        with open(args.spec) as f:
            spec_doc = json.load(f)
        if isinstance(spec_doc, dict):
            specs, spec_out = spec_doc["scenarios"], spec_doc.get("out")
        else:
            specs, spec_out = spec_doc, None
        payloads = []
        for spec in specs:
            payload = build(spec, args.allow_recent)
            if spec.get("out"):
                write_js([payload], spec["out"], single=True)
            else:
                payloads.append(payload)
        if payloads:
            write_js(payloads,
                     args.out or spec_out or
                     "assets/charts/data/scenarios-chart-data.js",
                     single=False)
        return
    if not (args.index and args.date):
        ap.error("--index and --date required (or --spec / --fetch)")
    spec = dict(index=args.index, date=args.date, code=args.code,
                mode=args.mode, zoom_start=args.zoom_start,
                zoom_end=args.zoom_end, overview_end=args.overview_end,
                prev_from=args.prev_from, prev=args.prev,
                prior_close=args.prior_close,
                marks=[m.split("|", 1) for m in args.mark],
                extra_line=([float(args.extra_line.split("|")[0]),
                             args.extra_line.split("|", 1)[1]]
                            if args.extra_line else None))
    out = args.out or (f"assets/charts/data/"
                       f"{args.code or args.index + '-' + args.date}"
                       "-chart-data.js")
    write_js([build(spec, args.allow_recent)], out, single=True)


if __name__ == "__main__":
    main()
