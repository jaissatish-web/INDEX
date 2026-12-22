/* Dalal Desk Evening Dashboard data.
   UPDATE WORKFLOW: Satish says "update dashboard" -> Edison reads Sensibull
   (summary numbers only, source + timestamp) and edits ONLY this file,
   then pushes. No personal account data ever goes here. */
window.DASHBOARD_DATA = {
  lastUpdated: "22 Dec 2026 evening · OI refreshed 7:30 PM IST (as shown)",
  source: "Sensibull evening check 22 Dec 2026 (summary numbers) + index close.",
  status: "Updated with tonight's Sensibull summary data.",
  indices: {
    nifty: { name: "Nifty 50", close: 25465.20, change: -97, changePct: -0.38, future: 25484.70, vix: 13.4, expiry: "29 Dec 2026",
      note: "Close below 25,500 battlefield. Bounce buyers 25,570–25,610 trapped above; panic shorts near 25,250–25,300 were squeezed." },
    banknifty: { name: "Bank Nifty", close: 62739, change: -168, changePct: -0.27, future: 62788.4, expiry: "29 Dec 2026",
      note: "Below 63,000 call wall zone. Max pain 63,200 above spot — magnet up, but sellers defend 63,000–64,000." }
  },
  walls: {
    nifty: {
      call: [{strike:26000,oi:"148.9L (+23%)"},{strike:25500,oi:"85.8L (+45%)"},{strike:25700,oi:"85.0L (+82%)"}],
      put: [{strike:25500,oi:"98.0L (+17%)"},{strike:25000,oi:"80.5L (+24%)"},{strike:25400,oi:"57.5L (+175%)"},{strike:25300,oi:"45.3L (+102%)"}]
    },
    banknifty: {
      call: [{strike:64000,oi:"11.7L"},{strike:63000,oi:"8.6L"},{strike:63500,oi:"8.6L"}],
      put: [{strike:62000,oi:"8.6L (+11%)"},{strike:63000,oi:"7.1L"},{strike:62500,oi:"4.2L"}]
    }
  },
  oiChange: {
    nifty: "Fresh call writing heavy at 25,700 (+82%) and 25,500 (+45%); fresh put writing very heavy at 25,400 (+175%) and 25,300 (+102%). Both sides building — battlefield at 25,500, defence below at 25,400/25,300.",
    banknifty: "Put writing at 62,000 (+11%) defence below; call walls stacked 63,000–64,000 above. Range crowd, no panic."
  },
  pcrMaxPain: {
    nifty: { pcr: "0.8 (stock-data) / 0.95 (OI panel)", maxPain: 25500 },
    banknifty: { pcr: "0.8 (stock-data) / 0.95 (OI panel)", maxPain: 63200 }
  },
  iv: { nifty: "ATM IV 10.9 · IVP 27", banknifty: "ATM IV 14.4 · IVP 44", note: "India VIX 13.4. Nifty premium cheap-ish (IVP 27) — option buyers not overpaying; Bank Nifty mid (IVP 44)." },
  fiiDii: { fii: "−₹2,534 Cr (cash, sold)", dii: "+₹3,331 Cr (cash, bought)", note: "FII selling absorbed by DII buying — dip buyers exist below, panic is limited so far." },
  psychology: {
    parked: "Sellers parked 25,500–26,000 (biggest wall 26,000). Buyers parked 25,500 put wall + fresh defence 25,400/25,300. 25,500 is both-side battlefield and max-pain magnet.",
    trapped: "Bounce buyers 25,570–25,610 trapped above close. Panic shorts near 25,250–25,300 already squeezed — that fuel is spent. Weekend buyers 25,700–25,800 still above in pain.",
    doors: ["Reclaim 25,500, then 25,667 = trapped bounce buyers get relief exit; watch seller defence at 25,700 fresh wall",
            "Lose 25,400 with acceptance = fresh put writers trapped, pressure to 25,333 and 25,300 defence test",
            "Stay 25,400–25,500 = max-pain magnet, both sides bleed premium, WAIT day"],
    fuel: "Fuel above: trapped bounce/weekend buyers. Fuel below: fresh put writers at 25,400/25,300 if defence breaks. Acceptance decides, hunt first is likely."
  },
  perspective: {
    satish: "Satish view: pending — dictate your perspective and Edison will record it here.",
    scenarios: [
      { path: "Magnet range", detail: "25,400–25,500–25,667 range, max pain 25,500 pulls price, premium decay both sides." },
      { path: "Relief reclaim", detail: "Accept above 25,500/25,667, trapped buyers exit in relief, sellers defend 25,700." },
      { path: "Defence break", detail: "Accept below 25,400, fresh put writers trapped, pressure toward 25,333/25,300." }
    ],
    invalidation: "Range view wrong on acceptance beyond 25,667 up or 25,333 down with Bank Nifty confirming (63,200 reclaim / 62,500 loss)."
  },
  track: [
    { date: "2026-12-22", perspective: "Evening: 25,500 battlefield/max-pain magnet; bounce buyers trapped above, fresh put defence 25,400/25,300. Satish view pending.", result: "Pending next session", lesson: "" }
  ]
};

/* Structured fields driving every dashboard panel (same 22 Dec summary numbers).
   Daily update edits this file only: indices/walls above + fields below. */
window.DASHBOARD_DATA.view = {
  dateLabel: "22 Dec 2026",
  verdict: "25,500 is the battlefield. Bounce buyers trapped above, fresh put defence below.",
  heroSub: "Acceptance decides tomorrow — a hunt first is likely. Panic shorts near 25,250–25,300 were already squeezed; that fuel is spent.",
  scale: { lo: 25000, hi: 26000, spot: 25465, battlefield: 25500, putDefence: 25400, freshCall: 25700, callWall: 26000, putWall: 25000 },
  doors: [
    { kind:"up", tag:"Door 1 · Relief", title:"↑ Reclaim", trigger:"25,500 → 25,667",
      detail:"Accept above 25,500 and stay. Trapped bounce buyers get a relief exit. Fresh call wall at 25,700 (+82%) is where sellers defend next.",
      invalidation:"rejection back below 25,500 — relief was only an exit." },
    { kind:"flat", tag:"Door 2 · Magnet", title:"↔ Sideways", trigger:"25,400 – 25,667",
      detail:"Max pain 25,500 pulls price like a magnet. Both sides bleed premium. Best discipline may be WAIT and protect capital.",
      invalidation:"acceptance beyond 25,667 up or 25,333 down." },
    { kind:"down", tag:"Door 3 · Pressure", title:"↓ Defence break", trigger:"25,400 → 25,333",
      detail:"Accept below 25,400. Fresh put writers (+175%) become trapped fuel. Watch how fast they unwind toward 25,300 defence.",
      invalidation:"quick reclaim of 25,500 — the break was a hunt." }
  ],
  oiHighlights: [
    {label:"25,400 Put",pct:175,side:"put"},{label:"25,300 Put",pct:102,side:"put"},
    {label:"25,700 Call",pct:82,side:"call"},{label:"25,500 Call",pct:45,side:"call"},
    {label:"26,000 Call",pct:23,side:"call"},{label:"25,500 Put",pct:17,side:"put"}
  ],
  pcr: { low: 0.8, high: 0.95 },
  ivData: { vix: 13.4, niftyIv: 10.9, niftyIvp: 27, bankIv: 14.4, bankIvp: 44 },
  fiiDiiData: { fii: -2534, dii: 3331 }
};
