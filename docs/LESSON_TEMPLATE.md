# Dalal Desk Lesson Template — exact structure builders copy

Standard: `docs/LESSON_REVIEW_RUBRIC.md` (75 gate, 5 real scenarios,
simple English for a new/frustrated reader, base-rate honesty).
Data: publishable charts come **only** from Yahoo Finance 5m via
`tools/charts/build_scenario_yahoo.py`. The Upstox 1m pool is internal
research only — never publish its data or derived chart JS
(`docs/DATA_SOURCES.md`). Sessions must be **>30 days old**. As of
2026-12-11 the Yahoo cache covers 2026-10-01..2026-11-09 (26
sessions/index); publishable window ≈ 2026-10-13..2026-11-09.

## How to start a lesson (do not invent structure/CSS)

1. Copy `blog/trap-01-stop-loss-hunting.html` to
   `blog/<code>-<slug>.html` (e.g. `blog/open-02-gap-up-gap-down.html`).
   Keep its `<head>` shape, nav, and the whole inline `<style>` block
   verbatim — it defines `.crumbs .pathbar .summary .toc .card .two
   .good .bad .btn .caption .realchart .prevnext .draft .tvchart …`.
   Shared scenario/chart CSS also lives at the end of `css/styles.css`
   (`.scenario .scenario-kicker .scenario-q .answer-reveal .base-rate
   .tvchart*`). Add no new CSS unless a reviewer flags a real gap.
2. Replace every `{{PLACEHOLDER}}` below. One `<h1>` only. Keep the
   draft badge + draft comment until Satish's dictation finalises it.
3. Build the 5 scenario charts (commands below), wire the containers,
   add the lesson to `learn.html` (correct shelf) and `sitemap.xml`,
   set prev/next links, then run the reviewer skill (75 gate).

## The 5 scenarios (rubric mapping)

| # | Chart | Mode | Purpose |
|---|---|---|---|
| 1 | Bigger picture | `both` (overview+zoom buttons) | Prev session 13:00 → today 11:15 overview, zoom of the open; the main teaching case |
| 2 | Classic works case | `zoom` | Low-range zoom, concept works |
| 3 | Second works case | `zoom` | Other index or another day |
| 4 | Failure case | `zoom` | Concept fails — honesty/invalidation |
| 5 | Lookalike + practice | `zoom` | Trap/lookalike; question first, answer in reveal |

Pick varied dates/indices (scanner candidates are internal guidance
only; the published candles are Yahoo 5m). Label every chart honestly:
index, date, 5-minute timeframe, Yahoo Finance source. Never fabricate
1m from 5m. Prior close: pass `--prior-close`/`prior_close` with the
official close when known; default is the previous cached session's
last 5m close. Override is **required** for 2026-11-09 (Yahoo cache
misses the 2026-11-08 muhurat session).

## Build the chart data (one spec file per lesson)

```bash
cat > /tmp/{{code}}-scenarios.json <<'JSON'
[
 {"index":"nifty","date":"2026-10-13","code":"trap01-s1","mode":"both",
  "zoom_end":"10:45","prior_close":22363,
  "marks":[["09:15","1 · Hunt: wick below prior close"],
           ["10:05","3 · +50 min: reversal runs"]]},
 {"index":"banknifty","date":"2026-10-23","code":"trap01-s2","mode":"zoom",
  "zoom_end":"11:00","extra_line":[54500,"Round level 54,500"],
  "marks":[["09:30","1 · Close below the line"]]}
]
JSON
python3 tools/charts/build_scenario_yahoo.py \
  --spec /tmp/{{code}}-scenarios.json \
  --out assets/charts/data/{{code}}-scenarios.js
# refresh cache first if a date is missing:
python3 tools/charts/build_scenario_yahoo.py --fetch
```

Output is `window.DALAL_CHART_SCENARIOS = [ … ]`; each entry's `code`
must match a `data-chart-id` in the page. Zoom-only entries carry
`overview: []`, so no Overview button is shown for them. Single-chart
mode (`--index/--date/--code/--mode/--zoom-end/--mark/--out`) writes
`window.DALAL_CHART_DATA = {…}` instead. Full flags:
`python3 tools/charts/build_scenario_yahoo.py --help` and the module
docstring. The builder refuses sessions ≤30 days old.

## Page skeleton (copy, replace placeholders)

```html
<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<script>document.documentElement.classList.replace('no-js','js')</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#050f0b">
<title>{{Plain-English title}} ({{CODE}}) | Dalal Desk</title>
<meta name="description" content="{{One simple sentence + real chart case.}} Education only, not investment advice.">
<link rel="canonical" href="https://jaissatish-web.github.io/INDEX/blog/{{file}}.html">
<meta property="og:title" content="{{Same as title}}">
<meta property="og:description" content="{{Same as meta description}}">
<meta property="og:type" content="article">
<meta property="og:url" content="https://jaissatish-web.github.io/INDEX/blog/{{file}}.html">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230a7c42'/%3E%3Ctext x='32' y='44' font-size='34' font-family='Georgia' text-anchor='middle' fill='white'%3E%E2%82%B9%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..600;1,9..144,400..600&family=Manrope:wght@400..800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/styles.css">
<!-- DRAFT LIVE FOR REVIEW — Satish approved publishing drafts to see how they look; his final dictation is still coming. Do not present this draft text as final. -->
<style>
/* COPY THE ENTIRE INLINE <style> BLOCK FROM blog/trap-01-stop-loss-hunting.html VERBATIM */
</style>
</head>
<body>
<nav><div class="navin">
  <a class="logo" href="../index.html"><span class="mark">₹</span><span>Dalal Desk<small>TRADING PSYCHOLOGY</small></span></a>
  <div class="links"><a href="../index.html">Dashboard</a><a href="../learn.html" class="active">Learn</a><a href="../market.html">Market Desk</a><a href="../tools/portfolio-tracker.html">Portfolio</a><a href="../tools.html">Tools</a></div>
</div></nav>

<div class="wrap">
<header class="hero">
  <div class="eyebrow">{{Shelf name}} · Concept {{CODE}}<span class="draft">Draft lesson — Satish's final dictation coming</span></div>
  <h1>{{Simple headline, <em>second half in em</em>.}}</h1>
  <p class="oneline">{{One-line promise in simple English.}}</p>
  <p class="meta">Beginner–Intermediate · Simple English · Real historical candle cases · Education only</p>
</header>
<nav class="crumbs" aria-label="Breadcrumb"><a href="../learn.html">Learn</a><span>›</span><a href="../learn.html#{{shelf-anchor}}">{{Shelf name}}</a><span>›</span><span>{{CODE}}</span></nav>
<div class="pathbar"><span>Lesson {{n}} of {{total}}</span><span class="dots">{{one .dot per lesson in path, .on for this one}}</span><span>· {{x}} min read</span></div>
<div class="summary">
<div class="s"><div class="k">What you'll learn</div><p>{{One sentence.}}</p></div>
<div class="s"><div class="k">Practice</div><p>{{Pause-and-predict / paper-trade task.}}</p></div>
<div class="s"><div class="k">Daily checklist</div><p>Use it with <a href="../market.html#practice-checklist" style="color:#d8b978;font-weight:700">today's practice checklist</a> and the <a href="../market.html#three-check" style="color:#d8b978;font-weight:700">3-Check</a>.</p></div>
</div>
<nav class="toc" aria-label="Lesson contents"><a href="#what-retail-traders-are-thinking">What retail traders are thinking</a><a href="#see-it-on-candles">See it on candles</a><a href="#five-real-cases">Five real cases</a><a href="#when-it-works-when-it-fails">When it works, when it fails</a><a href="#practice-exercise-pause-and-predict">Practice exercise</a></nav>

<section id="what-retail-traders-are-thinking"><h2>What retail traders are thinking</h2>
  <p>{{Who is trapped, what they feel, in very simple English. Short sentences.}}</p>
</section>

<section id="see-it-on-candles"><h2>See it on candles</h2>
  <p>{{The signs, tied to markers 1/2/3. Explain every jargon word plainly.}}</p>
  <h3>Signs to recognise</h3>
  <ul><li>{{Sign — what the candle does, what it means.}}</li></ul>
</section>

<section id="five-real-cases"><h2>Five real cases</h2>
  <p>Real Nifty / Bank Nifty 5-minute candles, more than 30 days old, for education. Blue dashed line = prior close. Drag, pinch or scroll to inspect each chart.</p>

  <!-- Chart 1: bigger picture, overview + zoom -->
  <div class="scenario">
    <div class="scenario-kicker">Case 1 of 5 · Bigger picture</div>
    <h3>{{Index}}, {{date}} — {{what happened, plainly}}</h3>
    <p>{{Yesterday: who was parked where. Today: the open. Prior close {{n}}.}}</p>
    <div data-chart-id="{{code}}-s1" aria-label="Interactive real {{index}} 5-minute chart, previous session {{prev date}} and {{date}}: {{describe candles/markers for screen readers}}."></div>
    <figure class="realchart" data-chart-fallback-for="{{code}}-s1"><img src="../assets/charts/{{fallback}}.svg" alt="{{Same description as aria-label}}" loading="lazy">
    <figcaption class="caption">Real historical candles: {{index}}, previous session {{prev date}} (from 13:00) + {{date}} open, 5-minute timeframe, IST. White chart drawn by Dalal Desk from Yahoo Finance data — not a TradingView or video screenshot. Use Overview to see yesterday into today, Zoom for the open. Education only.</figcaption></figure>
    <ul>
      <li><strong>Previous day — who is parked?</strong> {{…}}</li>
      <li><strong>09:15 — {{moment}}.</strong> {{Candle fact + feeling.}}</li>
      <li><strong>+10 / +50 min — the shift.</strong> {{…}}</li>
    </ul>
  </div>

  <!-- Charts 2-4: zoom only. Repeat this block; kicker changes:
       Case 2 · Classic case / Case 3 · Second case, other index /
       Case 4 · Failure case (say plainly that it failed) -->
  <div class="scenario">
    <div class="scenario-kicker">Case 2 of 5 · Classic case</div>
    <h3>{{Index}}, {{date}} — {{headline}}</h3>
    <p>{{Setup in 2-3 simple sentences. Prior close {{n}}.}}</p>
    <div data-chart-id="{{code}}-s2" data-chart-height="380" aria-label="Interactive real {{index}} 5-minute chart, {{date}} open: {{description}}."></div>
    <p class="caption">Real {{index}} 5-minute candles, {{date}} 09:15–{{zoom end}} IST, drawn by Dalal Desk from Yahoo Finance data. Education only.</p>
    <ul><li><strong>{{time}} — {{moment}}.</strong> {{…}}</li></ul>
  </div>
  <!-- … s3, s4 identical shape … -->

  <!-- Chart 5: lookalike + practice. Question BEFORE the reveal;
       do not give the answer away in the heading/caption. -->
  <div class="scenario">
    <div class="scenario-kicker">Case 5 of 5 · Lookalike — your turn</div>
    <h3>{{Index}}, {{date}} — pause and predict</h3>
    <p>{{Setup only. Stop before the outcome.}}</p>
    <div data-chart-id="{{code}}-s5" data-chart-height="380" aria-label="Interactive real {{index}} 5-minute chart, {{date}} open, practice case."></div>
    <p class="caption">Real {{index}} 5-minute candles, {{date}} 09:15–{{zoom end}} IST, drawn by Dalal Desk from Yahoo Finance data. Education only.</p>
    <div class="scenario-q">
      <p><strong>Before you open the answer, write:</strong></p>
      <ul>
        <li>Who is trapped here, and where are their stops?</li>
        <li>Do you expect {{concept outcome}} or {{failure outcome}}? Why?</li>
        <li>What candle would prove you wrong?</li>
      </ul>
    </div>
    <details class="answer-reveal">
      <summary>Reveal the answer</summary>
      <p>{{What actually happened, candle by candle, and the lesson.}}</p>
    </details>
  </div>

  <div class="base-rate">
    <div class="k">Honest base rate</div>
    <p>{{How often this roughly happens / in how many of the cases above it worked. This is a probability, not a promise. No tip, no guarantee.}}</p>
  </div>
</section>

<section id="when-it-works-when-it-fails"><h2>When it works, when it fails</h2>
  <div class="two">
    <div class="card good"><h3 style="margin-top:0">The read is right</h3>
      <ul><li>{{Condition.}}</li></ul></div>
    <div class="card bad"><h3 style="margin-top:0">Invalidation — idea finished</h3>
      <ul><li>{{Candle behaviour that kills the idea. Never average against it.}}</li></ul></div>
  </div>
  <h3>Common mistakes</h3>
  <ul><li>{{Mistake, plainly.}}</li></ul>
</section>

<section id="practice-exercise-pause-and-predict"><h2>Practice exercise — pause and predict</h2>
  <div class="card">
    <p>{{Replay/scroll task on a session at least a month old; score process, not profit.}}</p>
    <a class="btn btn-p" href="../market.html#practice-checklist">Open today's practice checklist</a>
    <a class="btn btn-g" href="../tools/position-size-calculator.html">Size your trade first</a>
  </div>
  <p><strong>Journal prompt:</strong> {{One question.}}</p>
</section>

<div class="prevnext"><a href="{{prev file or ../learn.html}}"><div class="k">← Previous</div><div class="t">{{Prev CODE · Title / Back to library}}</div></a><a class="next" href="{{next file}}"><div class="k">Next →</div><div class="t">{{Next CODE · Title}}</div></a></div>
<footer class="foot">
  <p>Dalal Desk · Concept {{CODE}} · {{Shelf name}}. Education only — not investment advice, not a recommendation, no return is promised or implied. Charts are Dalal Desk drawings from real historical candle data, labelled with index, date, timeframe and source — not TradingView or video screenshots. Trading involves risk of loss; practise on paper before risking capital.</p>
  <p style="margin-top:10px"><a href="../learn.html" style="color:#d8b978">← Back to Concept Library</a> · <a href="../market.html" style="color:#d8b978">Market Desk</a> · <a href="../index.html" style="color:#d8b978">Dashboard</a></p>
</footer>
</div>
<script src="../assets/vendor/lightweight-charts.standalone.production.js"></script>
<script src="../assets/charts/data/{{code}}-scenarios.js"></script>
<script src="../js/lesson-chart.js"></script>
</body>
</html>
```

## Chart wiring rules

- Script order is fixed: vendor library → chart-data JS →
  `../js/lesson-chart.js`. One data file per lesson.
- Every `data-chart-id` must equal a scenario `code` in the data file.
  A missing match leaves the fallback visible and logs a console
  warning — check the console before review.
- Chart 1 (`mode:"both"`) gets Overview/Zoom buttons automatically;
  zoom-only charts get none. Optional: `data-default-view="zoom"` to
  start on zoom, `data-chart-height="380"` for scenario zooms.
- Static fallback (chart 1 at minimum): `<figure class="realchart"
  data-chart-fallback-for="{{code}}-s1">` with a real alt text; it is
  hidden once the interactive chart draws. Legacy single-chart pages
  (`#dalal-chart` + `#dalal-chart-fallback` + `DALAL_CHART_DATA`, the
  existing 3 lessons) keep working unchanged — do not convert them
  unless rebuilding that lesson to the 5-scenario standard.
- Legend/footnote timeframe + source come from the data
  (`timeframe: 5`, `source: "Yahoo Finance"`) — never edit them in HTML.

## Pre-review checklist

- [ ] 5 real scenarios, varied dates/indices, failure case included
- [ ] Every session >30 days old; prior closes verified/overridden
- [ ] Simple English, jargon explained, encouraging tone
- [ ] Base-rate note present; no tips/guarantees; disclaimer intact
- [ ] Breadcrumb, path bar, summary, sticky contents, prev/next set
- [ ] Title/meta/OG/canonical unique; one H1; alt/aria descriptions
- [ ] Linked from `learn.html` shelf; entry added to `sitemap.xml`
- [ ] Phone width: no horizontal overflow; charts drag/zoom
- [ ] Reviewer skill score ≥75 before presenting as final
