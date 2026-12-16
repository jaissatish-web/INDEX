# Generate clearly-labelled SYNTHETIC candlestick SVGs for the three featured lessons.
# All data invented. No real market values, no dates.
import os

# Portable: write the SVGs beside this script (assets/charts/synthetic/),
# whatever checkout it lives in.
OUT = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

W, H = 800, 440
PAD_L, PAD_R, PAD_T, PAD_B = 78, 24, 74, 58

def gen(name, candles, lines, extra_text=None):
    """candles: list of (o,h,l,c). lines: list of (price, color, dasharray, label)."""
    all_h = max(h for _, h, _, _ in candles)
    all_l = min(l for _, _, l, _ in candles)
    for p, _, _, _ in lines:
        all_h = max(all_h, p); all_l = min(all_l, p)
    span = (all_h - all_l) or 1.0
    all_h += span * 0.06; all_l -= span * 0.06
    span = all_h - all_l
    plot_w = W - PAD_L - PAD_R
    plot_h = H - PAD_T - PAD_B
    n = len(candles)
    step = plot_w / n
    bw = max(10, min(22, step * 0.55))

    def Y(p): return PAD_T + (all_h - p) / span * plot_h
    def X(i): return PAD_L + i * step + step / 2

    e = []
    e.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">')
    e.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    # SYNTHETIC banner
    e.append(f'<rect x="0" y="0" width="{W}" height="40" fill="#fff3cd"/>')
    e.append(f'<text x="{W/2}" y="26" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="19" font-weight="bold" fill="#8a5a00">SYNTHETIC PRACTICE CHART — INVENTED DATA, NOT REAL MARKET DATA</text>')
    if extra_text:
        e.append(f'<text x="{W/2}" y="62" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="15" fill="#444444">{extra_text}</text>')
    # grid + axis labels
    for k in range(5):
        p = all_l + span * k / 4
        y = Y(p)
        e.append(f'<line x1="{PAD_L}" y1="{y:.1f}" x2="{W-PAD_R}" y2="{y:.1f}" stroke="#eceff1" stroke-width="1"/>')
        e.append(f'<text x="{PAD_L-8}" y="{y+4:.1f}" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="12" fill="#787b86">{p:.1f}</text>')
    # reference lines
    for p, color, dash, label in lines:
        y = Y(p)
        e.append(f'<line x1="{PAD_L}" y1="{y:.1f}" x2="{W-PAD_R}" y2="{y:.1f}" stroke="{color}" stroke-width="1.6" stroke-dasharray="{dash}"/>')
        e.append(f'<text x="{W-PAD_R-6}" y="{y-5:.1f}" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="12" font-weight="bold" fill="{color}">{label}</text>')
    # candles
    for i, (o, h, l, c) in enumerate(candles):
        up = c >= o
        col = "#1b7a3e" if up else "#c0392b"
        x = X(i)
        yh, yl = Y(h), Y(l)
        yo, yc = Y(o), Y(c)
        top, bot = min(yo, yc), max(yo, yc)
        e.append(f'<line x1="{x:.1f}" y1="{yh:.1f}" x2="{x:.1f}" y2="{yl:.1f}" stroke="{col}" stroke-width="1.4"/>')
        bh = max(2.0, bot - top)
        e.append(f'<rect x="{x-bw/2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}" stroke="{col}" stroke-width="1"/>')
    # baseline label
    e.append(f'<text x="{PAD_L}" y="{H-14}" font-family="Arial,Helvetica,sans-serif" font-size="13" fill="#444444">Invented 5-minute-style candles, invented price units, no date. Drawn for Dalal Desk practice only.</text>')
    e.append(f'<text x="{W-PAD_R}" y="{H-14}" text-anchor="end" font-family="Arial,Helvetica,sans-serif" font-size="13" fill="#8a5a00" font-weight="bold">SYNTHETIC</text>')
    e.append('</svg>')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write("\n".join(e))
    print("wrote", name)

GREEN = "#1e6fb8", "6 4"

# ---------- OPEN-02: gap holds vs gap reverses (prior close = 100) ----------
pc = 100.0
# A: holds
a = [
 (101.8,101.9,101.3,101.6),
 (101.6,102.1,101.4,102.0),
 (102.0,102.2,101.6,101.7),
 (101.7,102.4,101.6,102.2),
 (102.2,102.5,101.9,102.1),
 (102.1,102.3,101.8,102.2),
 (102.2,102.7,102.1,102.6),
 (102.6,102.8,102.3,102.4),
 (102.4,102.6,102.2,102.5),
 (102.5,103.0,102.4,102.9),
 (102.9,103.1,102.6,102.7),
 (102.7,103.0,102.5,102.9),
]
gen("open02-synth-holds.svg", a, [(pc,"#1e6fb8","6 4","prior close 100 (invented)")],
    "Invented session A: gap up over the prior close. Question: does the gap hold?")

# B: reverses
b = [
 (101.8,102.2,101.7,102.1),
 (102.1,102.4,101.9,102.3),
 (102.3,102.5,101.9,102.0),
 (102.0,102.1,101.5,101.6),
 (101.6,101.8,101.1,101.2),
 (101.2,101.4,100.8,100.9),
 (100.9,101.2,100.4,100.6),
 (100.6,100.9,99.9,100.2),
 (100.2,100.4,99.6,99.8),
 (99.8,100.1,99.4,99.5),
 (99.5,99.8,99.2,99.3),
 (99.3,99.6,99.1,99.4),
]
gen("open02-synth-reverses.svg", b, [(pc,"#1e6fb8","6 4","prior close 100 (invented)")],
    "Invented session B: same kind of open. Question: does this gap hold?")

# ---------- MOM-02: range breaks and keeps going vs snaps back (box 99.0-100.2) ----------
box_top, box_bot = 100.2, 99.0
a = [
 (99.8,100.0,99.6,99.7),
 (99.7,99.9,99.3,99.4),
 (99.4,99.7,99.2,99.6),
 (99.6,100.1,99.5,100.0),
 (100.0,100.2,99.7,99.8),
 (99.8,100.2,99.6,99.9),
 (99.9,100.1,99.5,99.6),
 (99.6,99.9,99.3,99.8),
 (99.8,100.2,99.7,100.1),
 (100.1,100.3,99.9,100.2),
 (100.2,100.5,100.1,100.4),
 (100.4,100.6,100.2,100.5),
 (100.5,100.9,100.4,100.8),
 (100.8,101.1,100.7,101.0),
 (101.0,101.4,100.9,101.3),
 (101.3,101.5,101.1,101.4),
]
lines_m = [(box_top,"#c0392b","6 4","box top (invented)"),(box_bot,"#1e6fb8","6 4","box bottom (invented)")]
gen("mom02-synth-keeps-going.svg", a, lines_m,
    "Invented session A: a sideways range. Question: if it breaks, does it keep going?")

b = [
 (99.8,100.0,99.6,99.7),
 (99.7,99.9,99.3,99.4),
 (99.4,99.7,99.2,99.6),
 (99.6,100.1,99.5,100.0),
 (100.0,100.2,99.7,99.8),
 (99.8,100.2,99.6,99.9),
 (99.9,100.1,99.5,99.6),
 (99.6,99.9,99.3,99.8),
 (99.8,100.2,99.7,100.1),
 (100.1,100.5,100.0,100.4),
 (100.4,100.5,99.9,100.0),
 (100.0,100.2,99.6,99.7),
 (99.7,100.1,99.5,100.0),
 (100.0,100.1,99.4,99.5),
 (99.5,99.8,99.2,99.3),
 (99.3,99.6,99.1,99.4),
]
gen("mom02-synth-snaps-back.svg", b, lines_m,
    "Invented session B: the same range. Question: does a break here keep going?")

# ---------- TRAP-03: breakout returns inside vs holds (level = 100.00) ----------
lv = 100.0
a = [
 (99.4,99.6,99.2,99.3),
 (99.3,99.7,99.2,99.6),
 (99.6,99.8,99.4,99.5),
 (99.5,99.9,99.4,99.8),
 (99.8,100.6,99.7,99.8),   # the poke: wick above, close back below
 (99.8,99.9,99.3,99.4),    # moves away inside
 (99.4,99.5,99.0,99.1),
 (99.1,99.3,98.9,99.0),
 (99.0,99.2,98.8,99.3),
 (99.3,99.4,99.0,99.1),
 (99.1,99.3,98.9,99.2),
 (99.2,99.4,99.0,99.1),
]
lines_t = [(lv,"#c0392b","6 4","level 100.00 (invented)")]
gen("trap03-synth-returns-inside.svg", a, lines_t,
    "Invented session A: price pokes above the level. Question: fake break or real one?")

b = [
 (99.4,99.6,99.2,99.3),
 (99.3,99.7,99.2,99.6),
 (99.6,99.8,99.4,99.5),
 (99.5,99.9,99.4,99.8),
 (99.8,100.5,99.7,100.3),  # closes above
 (100.3,100.6,100.1,100.4),
 (100.4,100.5,100.05,100.2),
 (100.2,100.7,100.1,100.6),
 (100.6,100.8,100.4,100.5),
 (100.5,100.9,100.4,100.8),
 (100.8,101.0,100.6,100.7),
 (100.7,100.9,100.6,100.9),
]
gen("trap03-synth-holds.svg", b, lines_t,
    "Invented session B: the same poke shape. Question: fake break or real one?")

print("done")