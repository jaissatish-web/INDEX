/* ============================================================
   Dalal Desk — Market Desk (market.html only)
   Delayed TradingView charts (lazy, with fallback),
   Today's 3-Check, option payoff simulator, sample chain.
   No live data, no scraping: charts are TradingView's widget,
   option numbers are illustrative samples.
   ============================================================ */
(function () {
  'use strict';
  const inrFmt = n => (n < 0 ? '-₹' : '₹') + Math.abs(Math.round(n)).toLocaleString('en-IN');
  const plainFmt = n => Math.round(n).toLocaleString('en-IN');

  /* ---------- delayed TradingView chart (lazy + fallback) ---------- */
  const tvWrap = document.getElementById('tv-wrap');
  const tvBox = document.getElementById('tv-chart');
  const tvFallback = document.getElementById('tv-fallback');
  const tvLoading = document.getElementById('tv-loading');
  const tvLink = document.getElementById('tv-fallback-link');
  const tabs = [...document.querySelectorAll('.market-tab')];
  let tvScriptPromise = null;
  let tvTimer = null;
  let tvPoll = null;
  let currentSymbol = 'NSE:NIFTY';
  let currentName = 'Nifty 50';

  function tvFallbackUrl(symbol) {
    return 'https://www.tradingview.com/symbols/' + symbol.replace(':', '-') + '/';
  }
  function showFallback() {
    if (tvLoading) tvLoading.hidden = true;
    if (tvFallback) tvFallback.hidden = false;
    if (tvLink) {
      tvLink.href = tvFallbackUrl(currentSymbol);
      tvLink.textContent = 'Open ' + currentName + ' on TradingView →';
    }
  }
  function loadTvScript() {
    if (window.TradingView) return Promise.resolve();
    if (tvScriptPromise) return tvScriptPromise;
    tvScriptPromise = new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = 'https://s3.tradingview.com/tv.js';
      s.async = true;
      s.onload = resolve;
      s.onerror = reject;
      document.head.appendChild(s);
    });
    return tvScriptPromise;
  }
  function renderChart() {
    if (!tvBox) return;
    tvBox.innerHTML = '';
    if (tvFallback) tvFallback.hidden = true;
    if (tvLoading) { tvLoading.hidden = false; tvLoading.textContent = 'Loading delayed ' + currentName + ' chart…'; }
    clearTimeout(tvTimer);
    clearInterval(tvPoll);
    // Hide the host "Loading..." overlay as soon as the widget iframe is in
    // the DOM, instead of leaving it over the widget until the 9s timer.
    // (Iframe presence alone is not proof the provider rendered candles.)
    tvPoll = setInterval(() => {
      if (tvBox.querySelector('iframe')) {
        clearInterval(tvPoll);
        if (tvLoading) tvLoading.hidden = true;
      }
    }, 250);
    // If no iframe appears, the widget was blocked — show the fallback.
    tvTimer = setTimeout(() => {
      clearInterval(tvPoll);
      if (!tvBox.querySelector('iframe')) showFallback();
      else if (tvLoading) tvLoading.hidden = true;
    }, 9000);
    loadTvScript().then(() => {
      if (!window.TradingView || !window.TradingView.widget) { showFallback(); return; }
      try {
        new window.TradingView.widget({
          autosize: true,
          symbol: currentSymbol,
          interval: '15',
          timezone: 'Asia/Kolkata',
          theme: 'light',
          style: '1',
          locale: 'en',
          hide_top_toolbar: false,
          hide_side_toolbar: true,
          allow_symbol_change: false,
          save_image: false,
          container_id: 'tv-chart'
        });
      } catch (e) { showFallback(); }
    }).catch(showFallback);
  }
  if (tvWrap && tabs.length) {
    tabs.forEach(tab => tab.addEventListener('click', () => {
      tabs.forEach(t => { t.classList.toggle('active', t === tab); t.setAttribute('aria-selected', String(t === tab)); });
      currentSymbol = tab.dataset.symbol;
      currentName = tab.dataset.name;
      renderChart();
    }));
    // Lazy: only load TradingView when the chart approaches the viewport.
    let started = false;
    const start = () => { if (!started) { started = true; renderChart(); } };
    if ('IntersectionObserver' in window) {
      const obs = new IntersectionObserver(entries => {
        if (entries.some(e => e.isIntersecting)) { obs.disconnect(); start(); }
      }, { rootMargin: '240px 0px' });
      obs.observe(tvWrap);
      setTimeout(start, 4000); // safety net if observer never fires
    } else start();
  }

  /* ---------- Today's 3-Check ---------- */
  const CK_KEY = 'dalaldesk_3check_v1';
  const ckBadge = document.getElementById('ck-badge');
  if (ckBadge) {
    const picked = name => document.querySelector('input[name="' + name + '"]:checked')?.value;
    const gapNote = {
      up: 'Gap up: late buyers are paying up and yesterday\'s shorts are underwater — trapped traders can fuel a sharp move either way.',
      down: 'Gap down: yesterday\'s longs are trapped above — their exits can accelerate a fall, and short-covering can snap it back.',
      flat: 'Flat open: no big overnight trapped inventory, so the day must build its own direction.'
    };
    function verdict(momentum, oi) {
      if (momentum === 'fast' && oi === 'negative') return {
        v: 'NEVER', cls: 'never',
        title: 'Today the correct trade is zero.',
        text: 'Fast price action against the positioning story is the worst combination — violent, unpredictable reversals and trapped traders on both sides. Protect capital and watch.'
      };
      if (momentum === 'fast' && oi === 'positive') return {
        v: 'FAST', cls: 'fast',
        title: 'A day worth trading — with discipline.',
        text: 'Chart and positioning tell the same story, so the trend has fuel behind it. Trade the trend, size the position before entry, and trail with discipline.'
      };
      if (momentum === 'slow' && oi === 'range') return {
        v: 'WAIT', cls: 'wait',
        title: 'Sideways day — flat is a position.',
        text: 'Slow candles and range-bound positioning agree: nobody has control. Moves will look exciting and fail. Wait for proof, or simply skip today.'
      };
      if (momentum === 'fast' && oi === 'range') return {
        v: 'WAIT', cls: 'wait',
        title: 'Speed without confirmation.',
        text: 'Momentum is fast but positioning has not confirmed it. Signal exists, proof does not — watch first, and trade only when the OI picture agrees.'
      };
      if (momentum === 'slow' && oi === 'positive') return {
        v: 'WAIT', cls: 'wait',
        title: 'Positioning is building, price is not proving it yet.',
        text: 'OI says something may be preparing, but slow candles mean no control yet. Do not anticipate — wait for fast, decisive candles to confirm.'
      };
      return {
        v: 'WAIT', cls: 'wait',
        title: 'Unwinding, not trending.',
        text: 'Slow momentum with negative OI usually means positions are being closed, not built. That is an exit ramp, not a highway — stay patient.'
      };
    }
    function currentCheck() {
      const momentum = picked('ck-momentum'), oi = picked('ck-oi'), gap = picked('ck-gap');
      return { momentum, oi, gap, ...verdict(momentum, oi) };
    }
    function renderVerdict() {
      const c = currentCheck();
      ckBadge.textContent = c.v;
      ckBadge.className = 'verdict-badge ' + c.cls;
      document.getElementById('ck-title').textContent = c.title;
      document.getElementById('ck-text').textContent = c.text + ' ' + gapNote[c.gap];
      return c;
    }
    document.querySelectorAll('input[name^="ck-"]').forEach(r => r.addEventListener('change', renderVerdict));
    renderVerdict();

    const loadHistory = () => {
      try { const h = JSON.parse(localStorage.getItem(CK_KEY)); return Array.isArray(h) ? h : []; }
      catch { return []; }
    };
    const istDate = (d = new Date()) => new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Kolkata' }).format(d);
    function renderHistory() {
      const history = loadHistory().slice().sort((a, b) => b.date.localeCompare(a.date));
      const list = document.getElementById('ck-history');
      const empty = document.getElementById('ck-empty');
      const streakEl = document.getElementById('ck-streak');
      list.innerHTML = history.slice(0, 7).map(h =>
        `<li><span class="hist-date">${h.date}</span>
           <span class="hist-badge ${h.verdict.toLowerCase()}">${h.verdict}</span>
           <span class="hist-detail">${h.momentum} momentum · ${h.oi} OI · gap ${h.gap}</span></li>`).join('');
      empty.hidden = history.length > 0;
      // Streak: consecutive calendar days logged, ending today or yesterday.
      let streak = 0;
      if (history.length) {
        const dates = new Set(history.map(h => h.date));
        const cursor = new Date(istDate() + 'T12:00:00');
        if (!dates.has(istDate(cursor))) cursor.setDate(cursor.getDate() - 1);
        while (dates.has(istDate(cursor))) { streak++; cursor.setDate(cursor.getDate() - 1); }
      }
      streakEl.textContent = streak > 1 ? '· ' + streak + '-day streak' : (history.length ? '· ' + history.length + ' logged' : '');
    }
    document.getElementById('ck-save').addEventListener('click', () => {
      const c = renderVerdict();
      const today = istDate();
      const history = loadHistory().filter(h => h.date !== today);
      history.push({ date: today, momentum: c.momentum, oi: c.oi, gap: c.gap, verdict: c.v });
      try { localStorage.setItem(CK_KEY, JSON.stringify(history)); } catch (e) { /* storage full/blocked */ }
      document.getElementById('ck-status').textContent = 'Saved for ' + today + ' (' + c.v + ') — only in your browser.';
      renderHistory();
    });
    renderHistory();
  }

  /* ---------- option payoff simulator ---------- */
  const poForm = document.getElementById('payoff-form');
  if (poForm) {
    const el = id => document.getElementById(id);
    const payoffAt = (type, strike, premium, lot, spot) =>
      lot * ((type === 'CE' ? Math.max(spot - strike, 0) : Math.max(strike - spot, 0)) - premium);
    function renderPayoff() {
      const type = el('po-type').value;
      const strike = Math.max(1, parseFloat(el('po-strike').value) || 0);
      const premium = Math.max(0, parseFloat(el('po-premium').value) || 0);
      const lot = Math.max(1, parseFloat(el('po-lot').value) || 1);
      const slider = el('po-spot');
      // Keep the slider window centred on the strike (±10%).
      const lo = Math.round(strike * 0.9 / 10) * 10, hi = Math.round(strike * 1.1 / 10) * 10;
      if (+slider.min !== lo || +slider.max !== hi) { slider.min = lo; slider.max = hi; }
      let spot = parseFloat(el('po-spot-num').value) || strike;
      spot = Math.min(hi, Math.max(lo, spot));
      slider.value = spot;
      el('po-spot-num').value = spot;

      const breakeven = type === 'CE' ? strike + premium : strike - premium;
      const maxLoss = premium * lot;
      const payoff = payoffAt(type, strike, premium, lot, spot);
      el('po-breakeven').textContent = plainFmt(breakeven);
      el('po-maxloss').textContent = inrFmt(-maxLoss);
      const poEl = el('po-payoff');
      poEl.textContent = inrFmt(payoff);
      poEl.closest('.result-cell').className = 'result-cell hero-cell' + (payoff < 0 ? ' neg' : '');
      el('po-note').textContent = type === 'CE'
        ? `Buying this call: you profit only if expiry spot is above breakeven ${plainFmt(breakeven)} (strike + premium). At ${plainFmt(spot)}, expiry payoff is ${inrFmt(payoff)} for one lot. Worst case is losing the full premium: ${inrFmt(-maxLoss)}.`
        : `Buying this put: you profit only if expiry spot is below breakeven ${plainFmt(breakeven)} (strike − premium). At ${plainFmt(spot)}, expiry payoff is ${inrFmt(payoff)} for one lot. Worst case is losing the full premium: ${inrFmt(-maxLoss)}.`;

      // SVG payoff curve (no libraries)
      const W = 720, H = 300, PADL = 64, PADR = 20, PADT = 22, PADB = 40;
      const yMax = Math.max(payoffAt(type, strike, premium, lot, type === 'CE' ? hi : lo), maxLoss) * 1.15 || 1;
      const yMin = -maxLoss * 1.6 - 1;
      const x = s => PADL + (s - lo) / (hi - lo) * (W - PADL - PADR);
      const y = p => PADT + (yMax - p) / (yMax - yMin) * (H - PADT - PADB);
      const pts = [];
      for (let i = 0; i <= 60; i++) {
        const s = lo + (hi - lo) * i / 60;
        pts.push(x(s).toFixed(1) + ',' + y(payoffAt(type, strike, premium, lot, s)).toFixed(1));
      }
      el('po-chart').innerHTML =
        `<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Payoff at expiry: breakeven ${plainFmt(breakeven)}, max loss ${inrFmt(-maxLoss)}">
          <line x1="${PADL}" x2="${W - PADR}" y1="${y(0)}" y2="${y(0)}" stroke="#d8d2bf" stroke-width="1.6"/>
          <line x1="${x(breakeven)}" x2="${x(breakeven)}" y1="${PADT}" y2="${H - PADB}" stroke="#0a7c42" stroke-width="1.4" stroke-dasharray="5 5"/>
          <text x="${x(breakeven)}" y="${PADT - 6}" text-anchor="middle" font-size="12" fill="#075e31" font-weight="700" font-family="Manrope">breakeven ${plainFmt(breakeven)}</text>
          <polyline points="${pts.join(' ')}" fill="none" stroke="#12211a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
          <circle cx="${x(spot)}" cy="${y(payoff)}" r="7" fill="${payoff >= 0 ? '#0a7c42' : '#b42318'}" stroke="#fff" stroke-width="2.5"/>
          <text x="${PADL}" y="${H - 14}" font-size="12" fill="#6b7c71" font-family="Manrope">${plainFmt(lo)}</text>
          <text x="${W - PADR}" y="${H - 14}" text-anchor="end" font-size="12" fill="#6b7c71" font-family="Manrope">${plainFmt(hi)}</text>
          <text x="${PADL - 10}" y="${y(0) + 4}" text-anchor="end" font-size="12" fill="#6b7c71" font-family="Manrope">₹0</text>
          <text x="${(PADL + W - PADR) / 2}" y="${H - 14}" text-anchor="middle" font-size="12" fill="#6b7c71" font-family="Manrope">spot at expiry →</text>
        </svg>`;
    }
    poForm.addEventListener('input', renderPayoff);
    poForm.addEventListener('submit', e => e.preventDefault());
    el('po-spot').addEventListener('input', e => { el('po-spot-num').value = e.target.value; renderPayoff(); });
    renderPayoff();
  }

  /* ---------- sample option chain: PCR + max pain ---------- */
  const chainBody = document.getElementById('chain-body');
  if (chainBody) {
    const SAMPLE = [
      { strike: 23800, callOI: 120000, putOI: 430000 },
      { strike: 23900, callOI: 180000, putOI: 350000 },
      { strike: 24000, callOI: 260000, putOI: 270000 },
      { strike: 24100, callOI: 340000, putOI: 190000 },
      { strike: 24200, callOI: 420000, putOI: 110000 }
    ];
    chainBody.innerHTML = SAMPLE.map((r, i) =>
      `<tr data-row="${i}">
         <td><input class="chain-input" type="number" inputmode="decimal" min="0" step="1000" value="${r.callOI}" data-side="callOI" data-i="${i}" aria-label="Sample call open interest at strike ${r.strike}"></td>
         <td class="sym">${plainFmt(r.strike)}</td>
         <td><input class="chain-input" type="number" inputmode="decimal" min="0" step="1000" value="${r.putOI}" data-side="putOI" data-i="${i}" aria-label="Sample put open interest at strike ${r.strike}"></td>
       </tr>`).join('');
    function renderChain() {
      const rows = SAMPLE.map((r, i) => ({
        strike: r.strike,
        callOI: Math.max(0, parseFloat(chainBody.querySelector(`[data-side="callOI"][data-i="${i}"]`).value) || 0),
        putOI: Math.max(0, parseFloat(chainBody.querySelector(`[data-side="putOI"][data-i="${i}"]`).value) || 0)
      }));
      const callTotal = rows.reduce((s, r) => s + r.callOI, 0);
      const putTotal = rows.reduce((s, r) => s + r.putOI, 0);
      const pcr = callTotal > 0 ? putTotal / callTotal : 0;
      // Max pain: expiry strike minimising total intrinsic value paid to buyers.
      let maxPain = rows[0].strike, minPain = Infinity;
      rows.forEach(candidate => {
        const pain = rows.reduce((s, r) =>
          s + r.callOI * Math.max(candidate.strike - r.strike, 0)
            + r.putOI * Math.max(r.strike - candidate.strike, 0), 0);
        if (pain < minPain) { minPain = pain; maxPain = candidate.strike; }
      });
      document.getElementById('chain-call-total').textContent = plainFmt(callTotal);
      document.getElementById('chain-put-total').textContent = plainFmt(putTotal);
      document.getElementById('chain-pcr').textContent = pcr ? pcr.toFixed(2) : '—';
      document.getElementById('chain-maxpain').textContent = plainFmt(maxPain);
      chainBody.querySelectorAll('tr').forEach((tr, i) =>
        tr.classList.toggle('maxpain-row', rows[i].strike === maxPain));
      document.getElementById('chain-note').textContent =
        `In this sample, PCR is ${pcr.toFixed(2)} (${plainFmt(putTotal)} put OI ÷ ${plainFmt(callTotal)} call OI) and max pain is ${plainFmt(maxPain)} — the expiry level where option buyers together collect the least. ` +
        'Try doubling the put OI at 23800: PCR rises and max pain can shift. That sensitivity is the lesson — these are sample numbers, not a market view.';
    }
    chainBody.addEventListener('input', renderChain);
    renderChain();
  }

  /* ---------- practice checklist ---------- */
  const pcGrid = document.getElementById('pc-grid');
  if (pcGrid) {
    const PC_KEY = 'dalaldesk_practice_checklist_v1';
    const boxes = Array.from(pcGrid.querySelectorAll('input[data-pc]'));
    function loadPc() {
      try { const s = JSON.parse(localStorage.getItem(PC_KEY)); return s && typeof s === 'object' ? s : {}; }
      catch (e) { return {}; }
    }
    function renderPc() {
      const done = boxes.filter(b => b.checked).length;
      document.getElementById('pc-fill').style.width = (boxes.length ? done / boxes.length * 100 : 0) + '%';
      document.getElementById('pc-status').textContent =
        done + ' of ' + boxes.length + ' done · saved only in your browser';
    }
    const saved = loadPc();
    boxes.forEach(b => {
      b.checked = !!saved[b.dataset.pc];
      b.addEventListener('change', () => {
        const state = loadPc();
        state[b.dataset.pc] = b.checked;
        try { localStorage.setItem(PC_KEY, JSON.stringify(state)); } catch (e) { /* storage full/blocked */ }
        renderPc();
      });
    });
    document.getElementById('pc-reset').addEventListener('click', () => {
      boxes.forEach(b => { b.checked = false; });
      try { localStorage.removeItem(PC_KEY); } catch (e) { /* storage blocked */ }
      renderPc();
    });
    renderPc();
  }
})();
