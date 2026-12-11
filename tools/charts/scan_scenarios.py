#!/usr/bin/env python3
"""Scan the cached 1m pool for lesson scenario candidates (Dalal Desk).

Reads assets/charts/data/pool/{nifty,banknifty}-1m.csv (see fetch_pool.py;
private research data, git-ignored, do not publish raw). For every session
it computes stats vs the prior session's official close (last 1m close,
which includes the closing-auction print) and scores named patterns.

Patterns:
  gap_up / gap_down          open far from prior close
  flat_open                  open within 0.05% of prior close
  hunt_reclaim_up            wick below prior close in first 30m, then a
                             1m close back above + runs up (TRAP-01 shape)
  hunt_reclaim_down          mirror: wick above, close back below, runs down
  acceptance_below           below prior close at +30/+60m, no reclaim
  acceptance_above           mirror
  round_reject               crosses a round level (100 Nifty / 500 Bank)
                             in first hour, back through it within 30m
  fake_breakout              breaks 15m opening range, back inside in 30m
  or_break_hold              breaks 15m opening range and extends >=0.25%
  sideways_chop              small day range, many prior-close crosses
  momentum_up / momentum_down big day move, close near the extreme
  gap_fill                   gap >=0.2% and price returns to prior close
  gap_hold                   gap >=0.2% and never returns to prior close

Usage for builders (pick 5 scenarios per lesson):
  python3 tools/charts/scan_scenarios.py --list-patterns
  python3 tools/charts/scan_scenarios.py --pattern hunt_reclaim_up --top 10
  python3 tools/charts/scan_scenarios.py --pattern flat_open --index banknifty
  python3 tools/charts/scan_scenarios.py --all --top 5 --json > /tmp/c.json
  python3 tools/charts/scan_scenarios.py --date 2026-10-13   # one session

Output columns: score, index, date, prior_close, open, gap%, day range%,
close vs prior%, plus pattern-specific evidence. Scores are ranking aids
only (points / % moves), not probabilities. Sessions are >30 days old in
the default pool; short sessions (e.g. muhurat, <300 candles) are flagged
and skipped unless --include-short.
"""
import argparse, csv, datetime, json, os, sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
POOL = os.path.join(ROOT, "assets", "charts", "data", "pool")
ROUND = {"nifty": 100, "banknifty": 500}


def load_sessions(idx):
    path = os.path.join(POOL, f"{idx}-1m.csv")
    if not os.path.exists(path):
        sys.exit(f"pool missing: {path} (run tools/charts/fetch_pool.py)")
    sessions = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f):
            sessions[r["datetime_ist"][:10]].append(
                (r["datetime_ist"][11:16], float(r["open"]), float(r["high"]),
                 float(r["low"]), float(r["close"])))
    return {d: sorted(v) for d, v in sessions.items()}


def pct(a, b):
    return 100.0 * (a - b) / b


def stats(idx, date, rows, prior_close):
    o, h = rows[0][1], max(r[2] for r in rows)
    l, c = min(r[3] for r in rows), rows[-1][4]
    first30 = [r for r in rows if r[0] < "09:45"]
    first60 = [r for r in rows if r[0] < "10:15"]
    at = {r[0]: r[4] for r in rows}
    crosses = sum(1 for a, b in zip(rows, rows[1:])
                  if (a[4] - prior_close) * (b[4] - prior_close) < 0)
    return dict(index=idx, date=date, candles=len(rows),
                prior_close=round(prior_close, 2), open=o, high=h, low=l,
                close=c, gap_pts=round(o - prior_close, 1),
                gap_pct=round(pct(o, prior_close), 3),
                range_pct=round(pct(h, l), 3),
                close_vs_prior_pct=round(pct(c, prior_close), 3),
                close_0945=at.get("09:44"), close_1015=at.get("10:14"),
                low_30m=min(r[3] for r in first30),
                high_30m=max(r[2] for r in first30),
                low_60m=min(r[3] for r in first60),
                high_60m=max(r[2] for r in first60),
                pc_crosses=crosses)


def first_close_beyond(rows, level, direction, start="09:15", end="15:30"):
    for t, o, h, l, c in rows:
        if start <= t < end and ((direction > 0 and c > level) or
                                 (direction < 0 and c < level)):
            return t, c
    return None


def score_patterns(idx, rows, s):
    """Return {pattern: (score, evidence)} for patterns this session shows."""
    pc, out = s["prior_close"], {}
    gap = s["gap_pct"]
    if gap >= 0.2:
        out["gap_up"] = (gap, f"gap +{s['gap_pts']} pts ({gap}%)")
    if gap <= -0.2:
        out["gap_down"] = (-gap, f"gap {s['gap_pts']} pts ({gap}%)")
    if abs(gap) <= 0.05:
        move = abs(s["close_vs_prior_pct"])
        out["flat_open"] = (move, f"gap {gap}%, day close {s['close_vs_prior_pct']}% vs prior")
    # Hunt + reclaim (wick beyond prior close early, close back, then run)
    for name, direction in (("hunt_reclaim_up", 1), ("hunt_reclaim_down", -1)):
        wick = (pc - s["low_30m"]) if direction > 0 else (s["high_30m"] - pc)
        if wick > 0.0005 * pc:  # wick at least 0.05% beyond the line
            reclaim = first_close_beyond(rows, pc, direction, end="10:15")
            if reclaim:
                after = [r for r in rows if r[0] >= reclaim[0]]
                run = (max(r[2] for r in after) - pc) if direction > 0 \
                    else (pc - min(r[3] for r in after))
                if run > 2 * wick:
                    out[name] = (round(abs(pct(pc + direction * run, pc)), 3),
                                 f"wick {wick:.0f} pts beyond prior close in 30m, "
                                 f"close back {reclaim[0]}, then ran {run:.0f} pts")
    # Acceptance on one side of prior close
    for name, direction in (("acceptance_below", -1), ("acceptance_above", 1)):
        c30, c60 = s["close_0945"], s["close_1015"]
        if c30 and c60 and direction * (c30 - pc) > 0 and \
                direction * (c60 - pc) > 0.001 * pc:
            back = first_close_beyond(rows, pc, -direction, start="09:45",
                                      end="11:15")
            if not back:
                out[name] = (round(abs(pct(c60, pc)), 3),
                             f"+30m {c30:.0f}, +60m {c60:.0f} vs prior {pc:.0f}, "
                             "no reclaim by 11:15")
    # Round-number overshoot + reject in first hour
    step = ROUND[idx]
    level = round(pc / step) * step
    for lv in (level - step, level, level + step):
        crossed = [r for r in rows if r[0] < "10:15" and r[3] < lv < r[2]]
        if not crossed:
            continue
        t0 = crossed[0][0]
        up_first = crossed[0][4] > lv
        back = first_close_beyond(rows, lv, -1 if up_first else 1,
                                  start=t0, end="10:45")
        if back and back[0] > t0:
            out["round_reject"] = (round(abs(pct(s["close"], lv)), 3),
                                   f"crossed {lv} at {t0}, closed back through "
                                   f"{back[0]}")
            break
    # Opening range (first 15m) break: hold vs fake
    or_rows = [r for r in rows if r[0] < "09:30"]
    or_h, or_l = max(r[2] for r in or_rows), min(r[3] for r in or_rows)
    for direction, edge in ((1, or_h), (-1, or_l)):
        brk = first_close_beyond(rows, edge, direction, start="09:30",
                                 end="10:15")
        if not brk:
            continue
        after = [r for r in rows if r[0] >= brk[0]]
        extend = (max(r[2] for r in after) - edge) if direction > 0 \
            else (edge - min(r[3] for r in after))
        back = first_close_beyond(rows, edge, -direction, start=brk[0],
                                  end="10:45")
        if back and extend < 0.0015 * pc:
            out["fake_breakout"] = (round(abs(pct(s["close"], edge)), 3),
                                    f"OR15 {'high' if direction>0 else 'low'} "
                                    f"{edge:.0f} broken {brk[0]}, back inside {back[0]}")
        elif extend >= 0.0025 * pc and not back:
            out["or_break_hold"] = (round(abs(pct(pc + direction * extend, pc)), 3),
                                    f"OR15 {'high' if direction>0 else 'low'} "
                                    f"{edge:.0f} broken {brk[0]}, extended {extend:.0f} pts")
    # Sideways chop
    if s["range_pct"] <= 0.45 and s["pc_crosses"] >= 6:
        out["sideways_chop"] = (s["pc_crosses"] - s["range_pct"],
                                f"day range {s['range_pct']}%, prior close "
                                f"crossed {s['pc_crosses']}x")
    # Momentum day: big move, close near extreme
    rng = s["high"] - s["low"]
    if rng > 0:
        pos = (s["close"] - s["low"]) / rng
        if s["close_vs_prior_pct"] >= 0.7 and pos >= 0.8:
            out["momentum_up"] = (s["close_vs_prior_pct"],
                                  f"close {s['close_vs_prior_pct']}% vs prior, "
                                  f"at {pos:.0%} of day range")
        if s["close_vs_prior_pct"] <= -0.7 and pos <= 0.2:
            out["momentum_down"] = (-s["close_vs_prior_pct"],
                                    f"close {s['close_vs_prior_pct']}% vs prior, "
                                    f"at {pos:.0%} of day range")
    # Gap fill / hold
    if abs(gap) >= 0.2:
        filled = first_close_beyond(rows, pc, -1 if gap > 0 else 1)
        if filled:
            out["gap_fill"] = (abs(gap), f"gap {gap}%, back to prior close {filled[0]}")
        else:
            out["gap_hold"] = (abs(gap), f"gap {gap}%, prior close never revisited")
    return out


PATTERNS = ["gap_up", "gap_down", "flat_open", "hunt_reclaim_up",
            "hunt_reclaim_down", "acceptance_below", "acceptance_above",
            "round_reject", "fake_breakout", "or_break_hold", "sideways_chop",
            "momentum_up", "momentum_down", "gap_fill", "gap_hold"]


def scan(indices, include_short=False):
    results = []
    for idx in indices:
        sessions = load_sessions(idx)
        dates = sorted(sessions)
        for prev_date, date in zip(dates, dates[1:]):
            rows = sessions[date]
            if len(rows) < 300 and not include_short:
                continue
            prior_close = sessions[prev_date][-1][4]
            s = stats(idx, date, rows, prior_close)
            s["prev_date"] = prev_date
            s["patterns"] = {k: {"score": round(v[0], 3), "evidence": v[1]}
                             for k, v in score_patterns(idx, rows, s).items()}
            results.append(s)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", choices=["nifty", "banknifty", "both"],
                    default="both")
    ap.add_argument("--pattern", choices=PATTERNS)
    ap.add_argument("--all", action="store_true", help="top N per pattern")
    ap.add_argument("--date", help="show full stats for one session")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--include-short", action="store_true")
    ap.add_argument("--list-patterns", action="store_true")
    args = ap.parse_args()
    if args.list_patterns:
        print("\n".join(PATTERNS))
        return
    indices = ["nifty", "banknifty"] if args.index == "both" else [args.index]
    results = scan(indices, args.include_short)
    if args.date:
        hit = [r for r in results if r["date"] == args.date]
        print(json.dumps(hit, indent=1) if args.json else
              "\n".join(f"{r['index']} {r['date']} prior {r['prior_close']} "
                        f"open {r['open']} gap {r['gap_pct']}% range "
                        f"{r['range_pct']}% close {r['close_vs_prior_pct']}% "
                        f"patterns {list(r['patterns'])}" for r in hit)
              or "no session (first pool day has no prior, or short session)")
        return
    patterns = PATTERNS if args.all else [args.pattern] if args.pattern \
        else PATTERNS
    out = {}
    for p in patterns:
        hits = sorted((r for r in results if p in r["patterns"]),
                      key=lambda r: -r["patterns"][p]["score"])[:args.top]
        out[p] = [dict(score=r["patterns"][p]["score"], index=r["index"],
                       date=r["date"], prev_date=r["prev_date"],
                       prior_close=r["prior_close"], open=r["open"],
                       gap_pct=r["gap_pct"], range_pct=r["range_pct"],
                       close_vs_prior_pct=r["close_vs_prior_pct"],
                       evidence=r["patterns"][p]["evidence"]) for r in hits]
    if args.json:
        print(json.dumps(out, indent=1))
        return
    for p, hits in out.items():
        print(f"\n== {p} ({len(hits)} shown) ==")
        for h in hits:
            print(f"{h['score']:>7}  {h['index']:<9} {h['date']}  prior "
                  f"{h['prior_close']:.0f} open {h['open']:.0f} gap "
                  f"{h['gap_pct']:+.2f}% range {h['range_pct']:.2f}% close "
                  f"{h['close_vs_prior_pct']:+.2f}%  {h['evidence']}")


if __name__ == "__main__":
    main()
