#!/usr/bin/env python3
"""Fetch/cache real 1-minute Nifty / Bank Nifty index candles (Upstox v3).

Source found 2026-12-11: GET https://api.upstox.com/v3/historical-candle/
{instrument_key}/minutes/1/{to_date}/{from_date} answers WITHOUT auth for
index keys (NSE_INDEX|Nifty 50, NSE_INDEX|Nifty Bank), 375 candles/session
(09:15-15:29 IST), max ~1 month per call (3-month range -> HTTP 400
UDAPI1148), history at least back to 2022-06 (2020-06 returned empty).

TERMS WARNING (see docs/DATA_SOURCES.md): Upstox's API Usage Policy allows
fetching/storing for PRIVATE use (own analysis/backtesting) and explicitly
forbids showing/redistributing the data on a website/app, including free
educational platforms. So this pool is for internal scenario research and
verification only. It is git-ignored and must NOT be pushed/published.
Public lesson chart data needs a source whose terms allow display, or
written clarification from Upstox (older community answers conflict with
the current policy page).

Usage:
  python3 tools/charts/fetch_pool.py                 # Jun-Nov 10 2026 pool
  python3 tools/charts/fetch_pool.py --from 2026-09-01 --to 2026-11-10
  python3 tools/charts/fetch_pool.py --index nifty --from 2026-10-01 --to 2026-10-31

Outputs (git-ignored): assets/charts/data/pool/{nifty,banknifty}-1m.csv
and derived {index}-5m.csv (5m aggregated FROM the real 1m, never reverse).
Existing rows are kept; re-running only fetches missing month chunks
unless --force. Requests are paced; stops immediately on HTTP 403/429.
"""
import argparse, csv, datetime, json, os, sys, time, urllib.error
import urllib.parse, urllib.request

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
POOL = os.path.join(ROOT, "assets", "charts", "data", "pool")
KEYS = {"nifty": "NSE_INDEX|Nifty 50", "banknifty": "NSE_INDEX|Nifty Bank"}


def fetch_chunk(key, frm, to):
    url = ("https://api.upstox.com/v3/historical-candle/"
           f"{urllib.parse.quote(key, safe='')}/minutes/1/{to}/{frm}")
    req = urllib.request.Request(url, headers={
        "Accept": "application/json", "User-Agent": "DalalDesk-research/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")[:300]
        print(f"HTTP {e.code} for {frm}..{to}: {body}", file=sys.stderr)
        if e.code in (403, 429):
            print("Rate-limit/block response: stopping, not retrying.",
                  file=sys.stderr)
            sys.exit(2)
        raise
    rows = {}
    for ts, o, h, l, c, *_ in data["data"]["candles"]:
        rows[ts] = (o, h, l, c)
    return rows


def month_chunks(frm, to):
    cur = frm
    while cur <= to:
        nxt = (cur.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
        yield cur, min(to, nxt - datetime.timedelta(days=1))
        cur = nxt


def load_existing(path):
    rows = {}
    if os.path.exists(path):
        with open(path) as f:
            for r in csv.DictReader(f):
                rows[r["datetime_ist"]] = (float(r["open"]), float(r["high"]),
                                           float(r["low"]), float(r["close"]))
    return rows


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["datetime_ist", "open", "high", "low", "close"])
        for ts in sorted(rows):
            o, h, l, c = rows[ts]
            w.writerow([ts, o, h, l, c])


def aggregate_5m(rows):
    agg = {}
    for ts in sorted(rows):
        dt = datetime.datetime.fromisoformat(ts)
        bucket = dt.replace(minute=dt.minute // 5 * 5, second=0)
        o, h, l, c = rows[ts]
        k = bucket.isoformat()
        if k in agg:
            a = agg[k]
            agg[k] = (a[0], max(a[1], h), min(a[2], l), c)
        else:
            agg[k] = (o, h, l, c)
    return agg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", choices=["nifty", "banknifty", "both"],
                    default="both")
    ap.add_argument("--from", dest="frm", default="2026-06-01")
    ap.add_argument("--to", default="2026-11-10",
                    help="default keeps sessions >30 days old on 2026-12-11")
    ap.add_argument("--force", action="store_true",
                    help="refetch chunks even if already cached")
    args = ap.parse_args()
    frm = datetime.date.fromisoformat(args.frm)
    to = datetime.date.fromisoformat(args.to)
    os.makedirs(POOL, exist_ok=True)
    indices = ["nifty", "banknifty"] if args.index == "both" else [args.index]
    for idx in indices:
        path = os.path.join(POOL, f"{idx}-1m.csv")
        rows = load_existing(path)
        have_days = {ts[:10] for ts in rows}
        for c_frm, c_to in month_chunks(frm, to):
            # a chunk counts as cached if it already holds sessions in range
            cached = any(c_frm.isoformat() <= d <= c_to.isoformat()
                         for d in have_days)
            if cached and not args.force:
                print(idx, c_frm, c_to, "cached, skip")
                continue
            got = fetch_chunk(KEYS[idx], c_frm.isoformat(), c_to.isoformat())
            rows.update(got)
            days = sorted({ts[:10] for ts in got})
            print(idx, c_frm, c_to, "fetched", len(got), "candles,",
                  len(days), "sessions",
                  f"{days[0]}..{days[-1]}" if days else "")
            time.sleep(1.0)  # pace requests; well inside rate limits
        write_csv(path, rows)
        write_csv(os.path.join(POOL, f"{idx}-5m.csv"), aggregate_5m(rows))
        days = sorted({ts[:10] for ts in rows})
        print(idx, "pool total", len(rows), "1m candles,", len(days),
              "sessions", days[0], "..", days[-1], "->", path)


if __name__ == "__main__":
    main()
