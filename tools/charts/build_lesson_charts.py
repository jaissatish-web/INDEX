#!/usr/bin/env python3
"""Dalal Desk lesson charts: own TradingView-STYLE white charts from real
historical OHLC data (Yahoo Finance). NOT TradingView screenshots and NOT
video screenshots. Sessions are >30 days old (SEBI education lag).

Yahoo intraday limits (checked 2026-12-11): 5m available via range=60d
(~60 trading days); 1m only via range=7d, so >30-day-old 1m is NOT
obtainable from this source. Zoom panels therefore use real 5m candles;
1m is never fabricated from 5m.

Usage: python3 tools/charts/build_lesson_charts.py
Outputs: assets/charts/*.svg + assets/charts/data/*.csv (exact candles used)
"""
import csv, datetime, json, os, urllib.request
from xml.sax.saxutils import escape

IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
CHART_DIR = os.path.join(ROOT, "assets", "charts")
DATA_DIR = os.path.join(CHART_DIR, "data")

LESSONS = [
    dict(code="trap01", symbol="%5ENSEI", name="NIFTY 50", exch="NSE",
         date="2026-10-13", prev="2026-10-12", prior_close=22363,
         title="Real case: Nifty stop hunt and reclaim",
         zoom_end="10:45",
         marks=[("2026-10-13 09:15", "low", "1 · Hunt: wick below prior close", "below"),
                ("2026-10-13 09:15", "close", "2 · Close back above the line", "right"),
                ("2026-10-13 10:05", "high", "3 · +50 min: reversal runs", "above")]),
    dict(code="open01", symbol="%5ENSEBANK", name="NIFTY BANK", exch="NSE",
         date="2026-09-30", prev="2026-09-29", prior_close=54260,
         title="Real case: Bank Nifty flat open, then acceptance",
         zoom_end="10:45", extra_line=(54500, "Round level 54,500"),
         marks=[("2026-09-30 09:15", "open", "1 · Flat open at prior close", "below"),
                ("2026-09-30 09:25", "close", "2 · +10 min: acceptance", "right"),
                ("2026-09-30 10:15", "high", "3 · +60 min: answer is up", "above")]),
    dict(code="line01", symbol="%5ENSEI", name="NIFTY 50", exch="NSE",
         date="2026-10-23", prev="2026-10-22", prior_close=22688,
         title="Real case: Nifty accepts below the prior close",
         zoom_end="11:00",
         marks=[("2026-10-23 09:30", "close", "1 · +15 min: close below", "above"),
                ("2026-10-23 10:00", "close", "2 · +45 min: no reclaim", "right"),
                ("2026-10-23 10:55", "low", "3 · +100 min: buyers exit", "below")]),
]

def fetch(symbol):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=60d&interval=5m&includePrePost=false"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    r = d["chart"]["result"][0]
    q = r["indicators"]["quote"][0]
    rows = []
    for i, t in enumerate(r["timestamp"]):
        if q["open"][i] is None:
            continue
        dt = datetime.datetime.fromtimestamp(t, IST)
        rows.append(dict(dt=dt, o=q["open"][i], h=q["high"][i],
                         l=q["low"][i], c=q["close"][i]))
    return rows

def fmt(v):
    return f"{v:,.0f}"

def panel(rows, x0, y0, w, h, prior_close, title, subtitle, marks=(),
          extra_line=None, divider_idx=None, divider_label=""):
    """One white TV-style panel. Returns svg fragment."""
    lo = min(min(r["l"] for r in rows), prior_close)
    hi = max(max(r["h"] for r in rows), prior_close)
    if extra_line:
        lo, hi = min(lo, extra_line[0]), max(hi, extra_line[0])
    pad = (hi - lo) * 0.09 or 10
    lo, hi = lo - pad, hi + pad
    axis_w = 74
    plot_w = w - axis_w
    top = y0 + 46          # legend area
    bot = y0 + h - 30      # time axis
    def X(i):
        return x0 + (i + 0.5) * plot_w / len(rows)
    def Y(v):
        return top + (hi - v) / (hi - lo) * (bot - top)
    s = []
    s.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#ffffff"/>')
    # gridlines + right price axis
    for k in range(6):
        v = lo + (hi - lo) * k / 5
        y = Y(v)
        s.append(f'<line x1="{x0}" x2="{x0+plot_w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e0e3eb" stroke-width="1"/>')
        s.append(f'<text x="{x0+plot_w+8}" y="{y+4:.1f}" font-size="13" fill="#5d606b" font-family="Arial,sans-serif">{fmt(v)}</text>')
    # vertical grid + time labels (about every 8 candles)
    step = max(1, len(rows) // 7)
    for i, r in enumerate(rows):
        if i % step == 0:
            s.append(f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{top}" y2="{bot}" stroke="#eef0f4"/>')
            s.append(f'<text x="{X(i):.1f}" y="{bot+20}" font-size="12.5" fill="#5d606b" text-anchor="middle" font-family="Arial,sans-serif">{r["dt"]:%d %b %H:%M}</text>')
    # session divider
    if divider_idx:
        x = x0 + divider_idx * plot_w / len(rows)
        s.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{bot}" stroke="#b2b5be" stroke-dasharray="4 4"/>')
        s.append(f'<text x="{x+6:.1f}" y="{top+16}" font-size="12.5" font-weight="bold" fill="#363a45" font-family="Arial,sans-serif">{escape(divider_label)}</text>')
        s.append(f'<text x="{x-6:.1f}" y="{top+16}" font-size="12.5" fill="#787b86" text-anchor="end" font-family="Arial,sans-serif">Previous session</text>')
    # prior close + extra line
    for val, lab, col in [(prior_close, f"Prior close {fmt(prior_close)}", "#2962ff")] + \
            ([(extra_line[0], extra_line[1], "#ff9800")] if extra_line else []):
        y = Y(val)
        s.append(f'<line x1="{x0}" x2="{x0+plot_w}" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="1.4" stroke-dasharray="6 5"/>')
        s.append(f'<rect x="{x0+plot_w+2}" y="{y-10:.1f}" width="{axis_w-4}" height="20" fill="{col}"/>')
        s.append(f'<text x="{x0+plot_w+8}" y="{y+4:.1f}" font-size="12.5" fill="#ffffff" font-family="Arial,sans-serif">{fmt(val)}</text>')
        s.append(f'<text x="{x0+8}" y="{y-6:.1f}" font-size="12.5" font-weight="bold" fill="{col}" font-family="Arial,sans-serif">{escape(lab)}</text>')
    # candles
    cw = max(2.0, min(16.0, plot_w / len(rows) * 0.62))
    for i, r in enumerate(rows):
        col = "#089981" if r["c"] >= r["o"] else "#f23645"
        s.append(f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{Y(r["h"]):.1f}" y2="{Y(r["l"]):.1f}" stroke="{col}" stroke-width="1.3"/>')
        y1, y2 = Y(max(r["o"], r["c"])), Y(min(r["o"], r["c"]))
        s.append(f'<rect x="{X(i)-cw/2:.1f}" y="{y1:.1f}" width="{cw:.1f}" height="{max(1.4, y2-y1):.1f}" fill="{col}"/>')
    # annotations
    by_time = {r["dt"].strftime("%Y-%m-%d %H:%M"): (i, r) for i, r in enumerate(rows)}
    for when, field, label, pos in marks:
        if when not in by_time:
            continue
        i, r = by_time[when]
        v = {"open": r["o"], "high": r["h"], "low": r["l"], "close": r["c"]}[field]
        cx, cy = X(i), Y(v)
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="none" stroke="#131722" stroke-width="2.2"/>')
        if pos == "below":
            tx, ty, anch = cx, min(bot - 6, cy + 30), "middle"
        elif pos == "above":
            tx, ty, anch = cx, max(top + 14, cy - 20), "middle"
        else:
            tx, ty, anch = min(x0 + plot_w - 8, cx + 16), cy - 12, "start"
        # white halo for readability over candles
        s.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-size="15" font-weight="bold" fill="#131722" text-anchor="{anch}" font-family="Arial,sans-serif" stroke="#ffffff" stroke-width="4" paint-order="stroke">{escape(label)}</text>')
    # legend (TV style, top-left)
    last = rows[-1]
    s.append(f'<text x="{x0+10}" y="{y0+22}" font-size="16" font-weight="bold" fill="#131722" font-family="Arial,sans-serif">{escape(title)}</text>')
    s.append(f'<text x="{x0+10}" y="{y0+40}" font-size="13" fill="#5d606b" font-family="Arial,sans-serif">{escape(subtitle)}   O {fmt(last["o"])}  H {fmt(last["h"])}  L {fmt(last["l"])}  C {fmt(last["c"])}</text>')
    s.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="#d1d4dc"/>')
    return "\n".join(s)

def main():
    os.makedirs(DATA_DIR, exist_ok=True)
    cache = {}
    for L in LESSONS:
        if L["symbol"] not in cache:
            cache[L["symbol"]] = fetch(L["symbol"])
        rows = cache[L["symbol"]]
        prev = [r for r in rows if r["dt"].strftime("%Y-%m-%d") == L["prev"]]
        cur = [r for r in rows if r["dt"].strftime("%Y-%m-%d") == L["date"]]
        assert prev and cur, (L["code"], len(prev), len(cur))
        # overview: previous session from 13:00 + current 09:15-11:15
        prev_part = [r for r in prev if r["dt"].strftime("%H:%M") >= "13:00"]
        cur_part = [r for r in cur if r["dt"].strftime("%H:%M") <= "11:15"]
        overview = prev_part + cur_part
        zoom = [r for r in cur if r["dt"].strftime("%H:%M") <= L["zoom_end"]]
        # save exact data used
        csv_path = os.path.join(DATA_DIR, f'{L["code"]}-{L["date"]}-5m.csv')
        with open(csv_path, "w", newline="") as f:
            wtr = csv.writer(f)
            wtr.writerow(["datetime_ist", "open", "high", "low", "close", "panel"])
            for r in overview:
                wtr.writerow([r["dt"].isoformat(), r["o"], r["h"], r["l"], r["c"], "overview"])
            for r in zoom:
                wtr.writerow([r["dt"].isoformat(), r["o"], r["h"], r["l"], r["c"], "zoom"])
        W, H1, H2, GAP = 1240, 430, 470, 26
        H = H1 + GAP + H2 + 34
        date_s = datetime.date.fromisoformat(L["date"]).strftime("%d %b %Y")
        prev_s = datetime.date.fromisoformat(L["prev"]).strftime("%d %b")
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(L["title"])}">',
               f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
        svg.append(panel(overview, 0, 0, W, H1, L["prior_close"],
                         f'{L["name"]} · 5 · {L["exch"]} — overview: previous session + today',
                         f'{prev_s} 13:00 → {date_s} 11:15 IST · real 5-minute candles',
                         extra_line=L.get("extra_line"),
                         divider_idx=len(prev_part), divider_label=date_s))
        svg.append(panel(zoom, 0, H1 + GAP, W, H2, L["prior_close"],
                         f'{L["name"]} · 5 · {L["exch"]} — zoom: {date_s} open',
                         f'09:15–{L["zoom_end"]} IST · real 5-minute candles · prior close {fmt(L["prior_close"])}',
                         marks=L["marks"], extra_line=L.get("extra_line")))
        svg.append(f'<text x="10" y="{H-10}" font-size="13" fill="#787b86" font-family="Arial,sans-serif">'
                   f'Chart drawn by Dalal Desk from Yahoo Finance ({L["symbol"].replace("%5E","^")}) historical data · '
                   f'{date_s} session, more than 30 days old · education only, not a recommendation</text>')
        svg.append("</svg>")
        # JS data for interactive Lightweight Charts embed.
        # time shifted +05:30 so the library's UTC axis reads IST wall time.
        def jsrows(rs):
            return [dict(time=int(r["dt"].timestamp()) + 19800,
                         open=round(r["o"], 2), high=round(r["h"], 2),
                         low=round(r["l"], 2), close=round(r["c"], 2)) for r in rs]
        payload = dict(
            code=L["code"], name=L["name"], date=L["date"], prev=L["prev"],
            priorClose=L["prior_close"],
            extraLine=(dict(price=L["extra_line"][0], title=L["extra_line"][1])
                       if L.get("extra_line") else None),
            overview=jsrows(overview), zoom=jsrows(zoom),
            dividerTime=int(cur_part[0]["dt"].timestamp()) + 19800,
            marks=[dict(time=int(datetime.datetime.strptime(m[0], "%Y-%m-%d %H:%M")
                                 .replace(tzinfo=IST).timestamp()) + 19800,
                        text=m[2]) for m in L["marks"]])
        with open(os.path.join(DATA_DIR, f'{L["code"]}-chart-data.js'), "w") as f:
            f.write("window.DALAL_CHART_DATA = " + json.dumps(payload) + ";\n")
        out = os.path.join(CHART_DIR, f'{L["code"]}-white-{L["date"]}.svg')
        with open(out, "w") as f:
            f.write("\n".join(svg))
        print(L["code"], "prev", len(prev_part), "overview", len(overview),
              "zoom", len(zoom), "prior_close_check prev_last_close", prev[-1]["c"],
              "cur_open", cur[0]["o"], "->", out)

if __name__ == "__main__":
    main()
