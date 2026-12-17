(() => {
  'use strict';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  /* ───────── 공통 서식 ───────── */
  const withCommas = (digits) => digits.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  const won = (n) => `${withCommas(String(Math.round(n)))}원`.replace('-,', '-');
  const numToStr = (n) => String(Number(n.toPrecision(12)));

  function fmtEntry(s) {
    if (s.includes('e')) return s;
    const neg = s.startsWith('-');
    const [i, f] = s.replace('-', '').split('.');
    return (neg ? '-' : '') + withCommas(i) + (f !== undefined ? '.' + f : '');
  }

  /* ───────── 기록 ───────── */
  const logList = $('#logList');
  const logEmpty = $('#logEmpty');
  const logClear = $('#logClear');

  function addLog(tag, expr, result) {
    const li = document.createElement('li');
    li.className = 'log-item';
    const meta = document.createElement('div');
    meta.className = 'log-meta';
    const t = document.createElement('span');
    t.className = 'log-tag';
    t.textContent = tag;
    const e = document.createElement('span');
    e.className = 'log-expr';
    e.textContent = expr;
    meta.append(t, e);
    const r = document.createElement('div');
    r.className = 'log-result';
    r.textContent = result;
    li.append(meta, r);
    logList.append(li);
    logList.scrollTop = logList.scrollHeight;
    logEmpty.hidden = true;
    logClear.hidden = false;
  }

  logClear.addEventListener('click', () => {
    logList.replaceChildren();
    logEmpty.hidden = false;
    logClear.hidden = true;
  });

  // 넓은 화면에서는 기록을 펼쳐 두고, 좁은 화면에서는 접어 둔다.
  const logBox = $('#log');
  logBox.open = window.matchMedia('(min-width: 860px)').matches;

  /* ───────── 테마 ───────── */
  const themeBtn = $('#themeToggle');
  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    const toLight = theme === 'dark';
    themeBtn.textContent = toLight ? '라이트로 보기' : '다크로 보기';
    themeBtn.setAttribute('aria-label', toLight ? '라이트 테마로 전환' : '다크 테마로 전환');
  }
  applyTheme(document.documentElement.dataset.theme === 'light' ? 'light' : 'dark');
  themeBtn.addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('calc-theme', next); } catch (e) { /* 저장 불가 환경은 무시 */ }
  });

  /* ───────── 탭 ───────── */
  const tabs = $$('[role="tab"]');
  function selectTab(tab, focus) {
    tabs.forEach((t) => {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      $('#' + t.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) tab.focus();
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => selectTab(tab));
    tab.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault();
      const d = e.key === 'ArrowRight' ? 1 : -1;
      selectTab(tabs[(i + d + tabs.length) % tabs.length], true);
    });
  });
  const basicActive = () => $('#tab-basic').getAttribute('aria-selected') === 'true';

  /* ───────── 기본 계산기 ───────── */
  const SYMBOL = { add: '+', sub: '−', mul: '×', div: '÷' };
  const exprEl = $('#expr');
  const entryEl = $('#entry');

  const calc = { tokens: [], entry: '0', awaiting: false, done: false, error: false, lastExpr: '' };

  function resetCalc() {
    Object.assign(calc, { tokens: [], entry: '0', awaiting: false, done: false, error: false, lastExpr: '' });
  }

  function tokensText(tokens) {
    return tokens.map((t) => (typeof t === 'number' ? fmtEntry(numToStr(t)) : SYMBOL[t])).join(' ');
  }

  function render() {
    entryEl.classList.remove('is-long', 'is-xlong', 'is-error');
    if (calc.error) {
      entryEl.textContent = '계산할 수 없어요';
      entryEl.classList.add('is-error');
      exprEl.textContent = calc.lastExpr;
      return;
    }
    const text = fmtEntry(calc.entry);
    entryEl.textContent = text;
    if (text.length > 12) entryEl.classList.add('is-xlong');
    else if (text.length > 9) entryEl.classList.add('is-long');
    exprEl.textContent = calc.done ? calc.lastExpr : tokensText(calc.tokens) || '\u00a0';
  }

  function evaluate(t) {
    const a = [t[0]];
    for (let i = 1; i < t.length; i += 2) {
      const op = t[i];
      const n = t[i + 1];
      if (op === 'mul') a[a.length - 1] *= n;
      else if (op === 'div') {
        if (n === 0) throw new Error('div0');
        a[a.length - 1] /= n;
      } else a.push(op, n);
    }
    let r = a[0];
    for (let i = 1; i < a.length; i += 2) r = a[i] === 'add' ? r + a[i + 1] : r - a[i + 1];
    return r;
  }

  function press(k) {
    if (calc.error) resetCalc();

    if (/^\d$/.test(k)) {
      if (calc.done) resetCalc();
      if (calc.awaiting) { calc.entry = '0'; calc.awaiting = false; }
      const digits = calc.entry.replace(/[-.]/g, '');
      if (digits.length >= 15) return;
      calc.entry = calc.entry === '0' ? k : calc.entry === '-0' ? '-' + k : calc.entry + k;
    } else if (k === 'dot') {
      if (calc.done) resetCalc();
      if (calc.awaiting) { calc.entry = '0'; calc.awaiting = false; }
      if (!calc.entry.includes('.')) calc.entry += '.';
    } else if (k in SYMBOL) {
      if (calc.done) { calc.tokens = [parseFloat(calc.entry)]; calc.done = false; calc.awaiting = false; }
      if (calc.awaiting) calc.tokens[calc.tokens.length - 1] = k;
      else { calc.tokens.push(parseFloat(calc.entry), k); calc.awaiting = true; }
    } else if (k === 'eq') {
      if (calc.done) return;
      const t = [...calc.tokens];
      if (calc.awaiting) t.pop();
      else t.push(parseFloat(calc.entry));
      if (t.length < 2) return;
      const text = tokensText(t);
      try {
        const result = numToStr(evaluate(t));
        calc.lastExpr = `${text} =`;
        calc.entry = result;
        calc.tokens = [];
        calc.awaiting = false;
        calc.done = true;
        addLog('기본', text, fmtEntry(result));
      } catch (e) {
        calc.error = true;
        calc.lastExpr = `${text} =`;
      }
    } else if (k === 'clear') {
      resetCalc();
    } else if (k === 'back') {
      if (calc.done || calc.awaiting) return;
      calc.entry = calc.entry.slice(0, -1);
      if (calc.entry === '' || calc.entry === '-') calc.entry = '0';
    } else if (k === 'pct') {
      calc.entry = numToStr(parseFloat(calc.entry) / 100);
      calc.awaiting = false;
    } else if (k === 'neg') {
      if (calc.entry === '0' && !calc.done) { calc.entry = '-0'; }
      else if (calc.entry.startsWith('-')) calc.entry = calc.entry.slice(1) || '0';
      else if (calc.entry !== '0') calc.entry = '-' + calc.entry;
      if (calc.awaiting) calc.awaiting = false;
    }
    render();
  }

  $$('.key').forEach((btn) => btn.addEventListener('click', () => press(btn.dataset.k)));

  const KEYMAP = {
    '+': 'add', '-': 'sub', '*': 'mul', x: 'mul', X: 'mul', '/': 'div',
    Enter: 'eq', '=': 'eq', Backspace: 'back', Escape: 'clear', Delete: 'clear',
    '%': 'pct', '.': 'dot', ',': 'dot',
  };

  document.addEventListener('keydown', (e) => {
    if (!basicActive() || e.ctrlKey || e.metaKey || e.altKey) return;
    const target = e.target;
    if (target.closest('input, [role="tablist"], #themeToggle, #logClear, summary')) return;
    const k = /^\d$/.test(e.key) ? e.key : KEYMAP[e.key];
    if (!k) return;
    // 키패드 버튼에 포커스가 있을 때 Enter/Space 가 클릭과 겹치지 않도록 한다.
    e.preventDefault();
    press(k);
    const btn = $(`.key[data-k="${k}"]`);
    if (btn) {
      btn.classList.add('is-pressed');
      setTimeout(() => btn.classList.remove('is-pressed'), 120);
    }
  });

  render();

  /* ───────── 할인·부가세 ───────── */
  const VAT = 0.1;
  const MODES = {
    price: {
      tag: '할인가',
      hint: '정가와 할인율을 넣으면 할인된 가격을 알려줘요.',
      fields: [
        { id: 'price', label: '정가', unit: '원', kind: 'won', placeholder: '59,000' },
        { id: 'rate', label: '할인율', unit: '%', kind: 'pct', placeholder: '30' },
      ],
      run(v) {
        if (v.price == null) return { error: '정가를 입력하세요.' };
        if (v.rate == null) return { error: '할인율을 입력하세요.' };
        if (v.rate > 100) return { error: '할인율은 100% 이하로 입력하세요.' };
        const sale = Math.round(v.price * (1 - v.rate / 100));
        return {
          expr: `${won(v.price)} ${numToStr(v.rate)}% 할인`,
          label: '할인가', main: won(sale),
          rows: [['절약액', won(v.price - sale)], ['정가', won(v.price)]],
        };
      },
    },
    rate: {
      tag: '할인율',
      hint: '정가와 판매가를 넣으면 몇 % 할인인지 알려줘요.',
      fields: [
        { id: 'price', label: '정가', unit: '원', kind: 'won', placeholder: '59,000' },
        { id: 'sale', label: '판매가', unit: '원', kind: 'won', placeholder: '41,300' },
      ],
      run(v) {
        if (v.price == null || v.price === 0) return { error: '정가를 입력하세요.' };
        if (v.sale == null) return { error: '판매가를 입력하세요.' };
        if (v.sale > v.price) return { error: '판매가가 정가보다 커요. 금액을 확인하세요.' };
        const rate = Math.round((1 - v.sale / v.price) * 1000) / 10;
        return {
          expr: `${won(v.price)} → ${won(v.sale)}`,
          label: '할인율', main: `${numToStr(rate)}%`,
          rows: [['절약액', won(v.price - v.sale)]],
        };
      },
    },
    split: {
      tag: '부가세',
      hint: '부가세가 포함된 합계에서 공급가액과 부가세(10%)를 나눠요.',
      fields: [{ id: 'total', label: '합계 금액', unit: '원', kind: 'won', placeholder: '110,000' }],
      run(v) {
        if (v.total == null) return { error: '합계 금액을 입력하세요.' };
        const supply = Math.round(v.total / (1 + VAT));
        return {
          expr: `합계 ${won(v.total)}에서 분리`,
          label: '공급가액', main: won(supply),
          rows: [['부가세 (10%)', won(v.total - supply)], ['합계', won(v.total)]],
        };
      },
    },
    add: {
      tag: '부가세',
      hint: '공급가액에 부가세(10%)를 더한 합계를 알려줘요.',
      fields: [{ id: 'supply', label: '공급가액', unit: '원', kind: 'won', placeholder: '100,000' }],
      run(v) {
        if (v.supply == null) return { error: '공급가액을 입력하세요.' };
        const vat = Math.round(v.supply * VAT);
        return {
          expr: `공급가액 ${won(v.supply)}에 더하기`,
          label: '합계', main: won(v.supply + vat),
          rows: [['부가세 (10%)', won(vat)], ['공급가액', won(v.supply)]],
        };
      },
    },
  };

  const form = $('#dealForm');
  const fieldsEl = $('#fields');
  const hintEl = $('#modeHint');
  const errEl = $('#dealError');
  const resultEl = $('#dealResult');
  let mode = 'price';

  function buildFields() {
    const m = MODES[mode];
    hintEl.textContent = m.hint;
    fieldsEl.replaceChildren();
    m.fields.forEach((f) => {
      const wrap = document.createElement('div');
      wrap.className = 'field';
      const label = document.createElement('label');
      label.htmlFor = 'f-' + f.id;
      label.textContent = f.label;
      const box = document.createElement('div');
      box.className = 'input-wrap';
      const input = document.createElement('input');
      input.id = 'f-' + f.id;
      input.name = f.id;
      input.type = 'text';
      input.inputMode = f.kind === 'won' ? 'numeric' : 'decimal';
      input.autocomplete = 'off';
      input.placeholder = f.placeholder;
      input.dataset.kind = f.kind;
      const unit = document.createElement('span');
      unit.className = 'unit';
      unit.textContent = f.unit;
      box.append(input, unit);
      wrap.append(label, box);
      fieldsEl.append(wrap);
    });
    errEl.textContent = '';
    resultEl.hidden = true;
  }

  fieldsEl.addEventListener('input', (e) => {
    const input = e.target;
    if (input.dataset.kind === 'won') {
      const digits = input.value.replace(/\D/g, '').slice(0, 13);
      input.value = digits ? withCommas(digits) : '';
    } else {
      let v = input.value.replace(/[^\d.]/g, '');
      const dot = v.indexOf('.');
      if (dot !== -1) v = v.slice(0, dot + 1) + v.slice(dot + 1).replace(/\./g, '').slice(0, 2);
      input.value = v.slice(0, 6);
    }
  });

  function readValues() {
    const v = {};
    MODES[mode].fields.forEach((f) => {
      const raw = $('#f-' + f.id).value.replace(/,/g, '');
      v[f.id] = raw === '' || raw === '.' ? null : parseFloat(raw);
    });
    return v;
  }

  function showResult(r) {
    resultEl.replaceChildren();
    const main = document.createElement('div');
    main.className = 'result-main';
    const l = document.createElement('span');
    l.textContent = r.label;
    const s = document.createElement('strong');
    s.textContent = r.main;
    main.append(l, s);
    const dl = document.createElement('dl');
    dl.className = 'result-rows';
    r.rows.forEach(([k, val]) => {
      const row = document.createElement('div');
      const dt = document.createElement('dt');
      dt.textContent = k;
      const dd = document.createElement('dd');
      dd.textContent = val;
      row.append(dt, dd);
      dl.append(row);
    });
    resultEl.append(main, dl);
    resultEl.hidden = false;
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const r = MODES[mode].run(readValues());
    if (r.error) {
      errEl.textContent = r.error;
      resultEl.hidden = true;
      return;
    }
    errEl.textContent = '';
    showResult(r);
    addLog(MODES[mode].tag, r.expr, `${r.label} ${r.main}`);
  });

  $$('input[name="mode"]', form).forEach((radio) => {
    radio.addEventListener('change', () => {
      mode = radio.value;
      buildFields();
    });
  });

  buildFields();
})();
