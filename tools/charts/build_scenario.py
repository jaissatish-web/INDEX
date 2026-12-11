#!/usr/bin/env python3
"""Build one lesson scenario chart-data JS from the cached 1m pool.

Output format is the SAME shape lessons already use
(assets/charts/data/*-chart-data.js, consumed by js/lesson-chart.js):

  window.DALAL_CHART_DATA = {code, name, date, prev, priorClose, extraLine,
                             overview: [{time,open,high,low,close}...],
                             zoom: [...], dividerTime, marks: [{time,text}]};

plus additive fields timeframe/source (current lesson-chart.js ignores
them; its legend still hardcodes "5" — update that label to data.timeframe
before publishing 1m zooms). Times are epoch+19800 so the library's UTC
axis reads IST wall time, matching build_lesson_charts.py.

Overview = previous session from --prev-from (default 13:00) + scenario
day until --overview-end (default 11:20, exclusive, so the
11:15 5m overview bar is complete), at 5m by default (bigger
picture). Zoom = scenario day 09:15..--zoom-end at --timeframe (1 or 5).
5m candles are aggregated from real 1m; 1m is never fabricated from 5m.
Prior close defaults to the previous pool session's last 1m close
(official close incl. closing auction); override with --prior-close.

TERMS: pool data is Upstox private-research data (docs/DATA_SOURCES.md).
Generated JS contains raw candles: do NOT publish it until the display
terms question is resolved. Use it locally / for review drafts only.

Examples (5 scenarios per lesson = 5 calls, or one --spec file):
  python3 tools/charts/build_scenario.py --index nifty --date 2026-10-13 \
      --code trap01-s1 --timeframe 1 --zoom-end 10:45 \
      --mark "09:15|1 · Hunt: wick below prior close" \
      --mark "09:19|2 · Close back above" \
      --out /tmp/trap01-s1-chart-data.js
  python3 tools/charts/build_scenario.py --spec scenarios.json
    # [{"index":"nifty","date":"2026-10-13","code":"trap01-s1",
    #   "timeframe":1,"zoom_end":"10:45","marks":[["09:15","Hunt"]],
    #   "extra_line":[22500,"Round 22,500"],"out":"assets/.../x.js"}, ...]
    # spec mode writes window.DALAL_CHART_SCENARIOS = [ {...}, ... ] to
    # --out (default assets/charts/data/scenarios-chart-data.js) unless a
    # spec entry has its own "out", which gets a single-scenario file.
"""
import argparse, csv, datetime, json, os, sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
POOL = os.path.join(ROOT, "assets", "charts", "data", "pool")
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
NAMES = {"nifty": "NIFTY 50", "banknifty": "NIFTY BANK"}


def load_sessions(idx):
    path = os.path.join(POOL, f"{idx}-1m.csv")
    if not os.path.exists(path):
        sys.exit(f"pool missing: {path} (run tools/charts/fetch_pool.py)")
    sessions = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f):
            dt = datetime.datetime.fromisoformat(r["datetime_ist"])
            sessions[r["datetime_ist"][:10]].append(
                dict(dt=dt, o=float(r["open"]), h=float(r["high"]),
                     l=float(r["low"]), c=float(r["close"])))
    return {d: sorted(v, key=lambda r: r["dt"]) for d, v in sessions.items()}


def resample(rows, minutes):
    if minutes == 1:
        return rows
    agg = {}
    for r in rows:
        bucket = r["dt"].replace(minute=r["dt"].minute // minutes * minutes,
                                 second=0)
        if bucket in agg:
            a = agg[bucket]
            a["h"], a["l"], a["c"] = max(a["h"], r["h"]), min(a["l"], r["l"]), r["c"]
        else:
            agg[bucket] = dict(dt=bucket, o=r["o"], h=r["h"], l=r["l"], c=r["c"])
    return [agg[k] for k in sorted(agg)]


def jsrows(rows):
    return [dict(time=int(r["dt"].timestamp()) + 19800,
                 open=round(r["o"], 2), high=round(r["h"], 2),
                 low=round(r["l"], 2), close=round(r["c"], 2)) for r in rows]


def build(spec):
    idx, date = spec["index"], spec["date"]
    sessions = load_sessions(idx)
    if date not in sessions:
        sys.exit(f"{idx} {date} not in pool ({min(sessions)}..{max(sessions)})")
    dates = sorted(sessions)
    prev = spec.get("prev") or dates[dates.index(date) - 1]
    prior_close = spec.get("prior_close") or round(sessions[prev][-1]["c"], 2)
    tf = int(spec.get("timeframe", 1))
    overview_tf = int(spec.get("overview_timeframe", 5))
    prev_part = [r for r in sessions[prev]
                 if r["dt"].strftime("%H:%M") >= spec.get("prev_from", "13:00")]
    cur_part = [r for r in sessions[date]
                if r["dt"].strftime("%H:%M") < spec.get("overview_end", "11:20")]
    overview = resample(prev_part, overview_tf) + resample(cur_part, overview_tf)
    zoom_rows = [r for r in sessions[date]
                 if r["dt"].strftime("%H:%M") <= spec.get("zoom_end", "10:45")]
    zoom = resample(zoom_rows, tf)
    marks = []
    for when, text in spec.get("marks", []):
        # snap mark time down to the zoom timeframe grid so it lands on a bar
        hh, mm = int(when[:2]), int(when[3:5])
        mm = mm // tf * tf
        dt = datetime.datetime.fromisoformat(
            f"{date}T{hh:02d}:{mm:02d}:00").replace(tzinfo=IST)
        marks.append(dict(time=int(dt.timestamp()) + 19800, text=text))
    extra = spec.get("extra_line")
    return dict(
        code=spec.get("code", f"{idx}-{date}"), name=NAMES[idx], date=date,
        prev=prev, priorClose=prior_close, timeframe=tf,
        source="Upstox v3 historical 1m (private research pool; see "
               "docs/DATA_SOURCES.md before publishing)",
        extraLine=(dict(price=extra[0], title=extra[1]) if extra else None),
        overview=jsrows(overview), zoom=jsrows(zoom),
        dividerTime=int(cur_part[0]["dt"].timestamp()) + 19800,
        marks=marks)


def write_single(payload, out):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w") as f:
        f.write("window.DALAL_CHART_DATA = " + json.dumps(payload) + ";\n")
    print(payload["code"], payload["name"], payload["date"],
          f"tf={payload['timeframe']}m overview={len(payload['overview'])} "
          f"zoom={len(payload['zoom'])} priorClose={payload['priorClose']}",
          "->", out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", choices=["nifty", "banknifty"])
    ap.add_argument("--date")
    ap.add_argument("--code")
    ap.add_argument("--timeframe", type=int, choices=[1, 5], default=1)
    ap.add_argument("--overview-timeframe", type=int, choices=[1, 5], default=5)
    ap.add_argument("--zoom-end", default="10:45")
    ap.add_argument("--overview-end", default="11:20",
                    help="exclusive end HH:MM for overview day part")
    ap.add_argument("--prev-from", default="13:00")
    ap.add_argument("--prior-close", type=float)
    ap.add_argument("--extra-line", help='"54500|Round level 54,500"')
    ap.add_argument("--mark", action="append", default=[],
                    help='"09:15|label" (repeatable)')
    ap.add_argument("--spec", help="JSON list of scenario specs")
    ap.add_argument("--out")
    args = ap.parse_args()
    if args.spec:
        specs = json.load(open(args.spec))
        payloads = []
        for spec in specs:
            payload = build(spec)
            if spec.get("out"):
                write_single(payload, spec["out"])
            else:
                payloads.append(payload)
        if payloads:
            out = args.out or os.path.join(
                ROOT, "assets", "charts", "data", "scenarios-chart-data.js")
            with open(out, "w") as f:
                f.write("window.DALAL_CHART_SCENARIOS = "
                        + json.dumps(payloads) + ";\n")
            print(len(payloads), "scenarios ->", out)
        return
    if not (args.index and args.date):
        ap.error("--index and --date required (or --spec)")
    spec = dict(index=args.index, date=args.date, code=args.code,
                timeframe=args.timeframe,
                overview_timeframe=args.overview_timeframe,
                zoom_end=args.zoom_end, overview_end=args.overview_end,
                prev_from=args.prev_from, prior_close=args.prior_close,
                marks=[m.split("|", 1) for m in args.mark],
                extra_line=([float(args.extra_line.split("|")[0]),
                             args.extra_line.split("|", 1)[1]]
                            if args.extra_line else None))
    out = args.out or os.path.join(
        ROOT, "assets", "charts", "data",
        f"{args.code or args.index + '-' + args.date}-chart-data.js")
    write_single(build(spec), out)


if __name__ == "__main__":
    main()
