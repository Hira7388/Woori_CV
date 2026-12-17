"use strict";

/* ===== 계산 엔진 (DOM 없이 동작, Node에서도 테스트 가능) ===== */

class CalcError extends Error {}

// 토큰 규칙: 위에서부터 먼저 맞는 것을 쓴다.
const RULES = [
  [/^(?:\d+\.?\d*|\.\d+)(?:E[+-]?\d+)?/, (m) => ({ t: "num", v: Number(m[0]) })],
  [/^(?:asin|acos|atan|sin|cos|tan|ln|log|abs)/, (m) => ({ t: "func", v: m[0] })],
  [/^√/, () => ({ t: "func", v: "sqrt" })],
  [/^∛/, () => ({ t: "func", v: "cbrt" })],
  [/^π/, () => ({ t: "const", v: Math.PI })],
  [/^e/, () => ({ t: "const", v: Math.E })],
  [/^Ans/, (m, ctx) => ({ t: "num", v: ctx.ans })],
  [/^[-+*/^!%()]/, (m) => ({ t: "op", v: m[0] })],
];

function tokenize(src, ctx) {
  const s = src.replace(/×/g, "*").replace(/÷/g, "/").replace(/−/g, "-").replace(/\s+/g, "");
  const tokens = [];
  let i = 0;
  while (i < s.length) {
    const rest = s.slice(i);
    let matched = false;
    for (const [re, make] of RULES) {
      const m = re.exec(rest);
      if (m) {
        tokens.push(make(m, ctx));
        i += m[0].length;
        matched = true;
        break;
      }
    }
    if (!matched) throw new CalcError("알 수 없는 문자: " + rest[0]);
  }
  return tokens;
}

function factorial(n) {
  if (!Number.isInteger(n) || n < 0) throw new CalcError("n!은 0 이상의 정수만 계산합니다");
  if (n > 170) throw new CalcError("계산 범위를 벗어났습니다");
  let r = 1;
  for (let k = 2; k <= n; k++) r *= k;
  return r;
}

function power(base, ex) {
  if (base === 0 && ex < 0) throw new CalcError("0으로 나눌 수 없습니다");
  if (base < 0 && !Number.isInteger(ex)) throw new CalcError("음수의 실수 거듭제곱은 계산할 수 없습니다");
  return Math.pow(base, ex);
}

// sin/cos 결과가 부동소수점 오차로 0 근처에 남는 경우(sin 180° 등)를 0으로 만든다.
const snap = (r) => (Math.abs(r) < 1e-14 ? 0 : r);

function applyFunc(name, x, deg) {
  const rad = deg ? (x * Math.PI) / 180 : x;
  const out = (r) => (deg ? (r * 180) / Math.PI : r);
  switch (name) {
    case "sin": return snap(Math.sin(rad));
    case "cos": return snap(Math.cos(rad));
    case "tan": {
      const c = Math.cos(rad);
      if (Math.abs(c) < 1e-14) throw new CalcError("tan이 정의되지 않는 각도입니다");
      return snap(Math.sin(rad)) / c;
    }
    case "asin":
      if (x < -1 || x > 1) throw new CalcError("sin⁻¹은 -1~1 범위만 계산합니다");
      return out(Math.asin(x));
    case "acos":
      if (x < -1 || x > 1) throw new CalcError("cos⁻¹은 -1~1 범위만 계산합니다");
      return out(Math.acos(x));
    case "atan": return out(Math.atan(x));
    case "ln":
      if (x <= 0) throw new CalcError("ln은 양수만 계산합니다");
      return Math.log(x);
    case "log":
      if (x <= 0) throw new CalcError("log는 양수만 계산합니다");
      return Math.log10(x);
    case "abs": return Math.abs(x);
    case "sqrt":
      if (x < 0) throw new CalcError("음수의 제곱근은 계산할 수 없습니다");
      return Math.sqrt(x);
    case "cbrt": return Math.cbrt(x);
  }
  throw new CalcError("알 수 없는 함수: " + name);
}

/**
 * 수식 문자열을 계산한다. eval은 쓰지 않고 재귀 하강 파서로 처리한다.
 * 우선순위(낮음→높음): + − / × ÷ 와 암묵적 곱 / 단항 − / ^ (우결합) / ! %
 */
function evaluate(src, { ans = 0, deg = true } = {}) {
  const tokens = tokenize(src, { ans });
  if (!tokens.length) throw new CalcError("수식이 비어 있습니다");

  // 닫히지 않은 괄호는 자동으로 닫는다.
  let depth = 0;
  for (const tk of tokens) {
    if (tk.t !== "op") continue;
    if (tk.v === "(") depth++;
    if (tk.v === ")" && --depth < 0) throw new CalcError("괄호가 맞지 않습니다");
  }
  while (depth-- > 0) tokens.push({ t: "op", v: ")" });

  let p = 0;
  const peek = () => tokens[p];
  const isOp = (v) => peek() && peek().t === "op" && peek().v === v;
  const expect = (v) => {
    if (!isOp(v)) throw new CalcError("괄호가 맞지 않습니다");
    p++;
  };
  const startsFactor = () => {
    const t = peek();
    return t && (t.t === "num" || t.t === "const" || t.t === "func" || (t.t === "op" && t.v === "("));
  };

  function parseExpr() {
    let v = parseTerm();
    while (isOp("+") || isOp("-")) {
      const op = tokens[p++].v;
      const r = parseTerm();
      v = op === "+" ? v + r : v - r;
    }
    return v;
  }

  function parseTerm() {
    let v = parseUnary();
    for (;;) {
      if (isOp("*")) {
        p++;
        v *= parseUnary();
      } else if (isOp("/")) {
        p++;
        const r = parseUnary();
        if (r === 0) throw new CalcError("0으로 나눌 수 없습니다");
        v /= r;
      } else if (startsFactor()) {
        v *= parsePower(); // 2π, 3(4+5), 2sin(30) 같은 암묵적 곱
      } else {
        return v;
      }
    }
  }

  function parseUnary() {
    if (isOp("-")) { p++; return -parseUnary(); }
    if (isOp("+")) { p++; return parseUnary(); }
    return parsePower();
  }

  function parsePower() {
    const base = parsePostfix();
    if (isOp("^")) {
      p++;
      return power(base, parseUnary()); // 오른쪽 결합: 2^3^2 = 2^(3^2)
    }
    return base;
  }

  function parsePostfix() {
    let v = parsePrimary();
    for (;;) {
      if (isOp("!")) { p++; v = factorial(v); }
      else if (isOp("%")) { p++; v /= 100; }
      else return v;
    }
  }

  function parsePrimary() {
    const t = tokens[p++];
    if (!t) throw new CalcError("수식이 완성되지 않았습니다");
    if (t.t === "num" || t.t === "const") return t.v;
    if (t.t === "func") {
      if (!isOp("(")) throw new CalcError("함수 뒤에는 ( 가 필요합니다");
      p++;
      const arg = parseExpr();
      expect(")");
      return applyFunc(t.v, arg, deg);
    }
    if (t.t === "op" && t.v === "(") {
      const v = parseExpr();
      expect(")");
      return v;
    }
    throw new CalcError("잘못된 수식입니다");
  }

  const result = parseExpr();
  if (p < tokens.length) throw new CalcError("잘못된 수식입니다");
  if (!Number.isFinite(result)) throw new CalcError("계산 범위를 벗어났습니다");
  return Number(result.toPrecision(12)); // 0.1+0.2 같은 부동소수점 오차 보정
}

function formatNumber(v) {
  if (Object.is(v, -0)) v = 0;
  const a = Math.abs(v);
  if (a !== 0 && (a >= 1e12 || a < 1e-6)) return v.toExponential().replace(/e\+?/, "E");
  return String(v);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { evaluate, formatNumber, CalcError };
}

/* ===== 화면 / 입력 처리 ===== */

if (typeof document !== "undefined") {
  const topEl = document.getElementById("top");
  const bigEl = document.getElementById("big");
  const stAngle = document.getElementById("st-angle");
  const stSecond = document.getElementById("st-second");
  const stMem = document.getElementById("st-mem");
  const listEl = document.getElementById("history-list");
  const emptyEl = document.getElementById("history-empty");

  let expr = "";
  let ans = 0;
  let memory = 0;
  let deg = true;
  let second = false;
  let justEvaluated = false;
  let errorState = false;
  let errMsg = "";
  const history = [];

  const show = (v) => formatNumber(v).replace(/-/g, "−");
  const CONTINUES = /^[+−×÷^!%]/; // 결과 뒤에 바로 이어 붙이면 Ans에 이어 쓰는 입력

  function clearError() {
    if (errorState) { errorState = false; expr = ""; }
  }

  function insert(text) {
    clearError();
    if (justEvaluated) {
      expr = CONTINUES.test(text) ? "Ans" : "";
      justEvaluated = false;
    }
    expr += text;
  }

  function fail(e) {
    if (!(e instanceof CalcError)) throw e;
    errorState = true;
    errMsg = e.message;
  }

  function currentValue() {
    if (justEvaluated) return ans;
    if (!expr) return 0;
    return evaluate(expr, { ans, deg });
  }

  function isWrappedNeg(s) {
    if (!s.startsWith("−(") || !s.endsWith(")")) return false;
    let d = 0;
    for (let i = 1; i < s.length; i++) {
      if (s[i] === "(") d++;
      else if (s[i] === ")" && --d === 0) return i === s.length - 1;
    }
    return false;
  }

  function toggleSign() {
    clearError();
    if (justEvaluated) { expr = "Ans"; justEvaluated = false; }
    if (!expr) expr = "−";
    else if (isWrappedNeg(expr)) expr = expr.slice(2, -1);
    else expr = "−(" + expr + ")";
  }

  function reciprocal() {
    clearError();
    if (justEvaluated) { expr = "Ans"; justEvaluated = false; }
    expr = expr ? "1÷(" + expr + ")" : "1÷(";
  }

  function backspace() {
    if (errorState) { errorState = false; expr = ""; return; }
    justEvaluated = false;
    expr = expr.replace(/(?:(?:asin|acos|atan|sin|cos|tan|ln|log|abs|[√∛])\(|Ans|.)$/s, "");
  }

  function evalExpr() {
    if (errorState || justEvaluated || !expr) return;
    try {
      const v = evaluate(expr, { ans, deg });
      ans = v;
      history.unshift({ expr, result: v });
      if (history.length > 30) history.pop();
      justEvaluated = true;
      renderHistory();
    } catch (e) {
      fail(e);
    }
  }

  function runAction(act) {
    switch (act) {
      case "second": second = !second; syncLabels(); break;
      case "deg": deg = !deg; break;
      case "clear": expr = ""; errorState = false; justEvaluated = false; break;
      case "back": backspace(); break;
      case "eval": evalExpr(); break;
      case "sign": toggleSign(); break;
      case "recip": reciprocal(); break;
      case "mc": memory = 0; break;
      case "mr": insert(show(memory)); break;
      case "mplus":
      case "mminus":
        try {
          const v = currentValue();
          memory = Number((memory + (act === "mplus" ? v : -v)).toPrecision(12));
        } catch (e) { fail(e); }
        break;
    }
  }

  function syncLabels() {
    document.querySelectorAll("[data-l2]").forEach((b) => {
      b.textContent = second ? b.dataset.l2 : b.dataset.l1;
    });
  }

  function preview() {
    if (!expr || /^[-−]?(?:\d+\.?\d*|\.\d+)(?:E[+-]?\d+)?$/.test(expr)) return "";
    try { return show(evaluate(expr, { ans, deg })); } catch { return ""; }
  }

  function render() {
    bigEl.classList.toggle("error", errorState);
    if (errorState) {
      topEl.textContent = expr;
      bigEl.textContent = errMsg;
    } else if (justEvaluated) {
      topEl.textContent = expr + " =";
      bigEl.textContent = show(ans);
    } else {
      const pv = preview();
      topEl.textContent = pv ? "= " + pv : "";
      bigEl.textContent = expr || "0";
    }
    bigEl.scrollLeft = bigEl.scrollWidth;
    topEl.scrollLeft = topEl.scrollWidth;

    stAngle.textContent = deg ? "DEG" : "RAD";
    stSecond.hidden = !second;
    stMem.hidden = memory === 0;
    document.querySelector('[data-act="second"]').classList.toggle("on", second);
    document.querySelector('[data-act="deg"]').textContent = deg ? "DEG" : "RAD";
  }

  function renderHistory() {
    listEl.replaceChildren();
    emptyEl.hidden = history.length > 0;
    history.forEach((h) => {
      const li = document.createElement("li");
      const btn = document.createElement("button");
      btn.type = "button";
      const r = document.createElement("span");
      r.className = "h-result";
      r.textContent = show(h.result);
      const x = document.createElement("span");
      x.className = "h-expr";
      x.textContent = h.expr;
      btn.append(x, r);
      btn.addEventListener("click", () => {
        expr = h.expr;
        errorState = false;
        justEvaluated = false;
        render();
      });
      li.append(btn);
      listEl.append(li);
    });
  }

  document.querySelectorAll("[data-l2]").forEach((b) => { b.dataset.l1 = b.textContent; });

  document.getElementById("keys").addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.dataset.act) {
      runAction(b.dataset.act);
    } else {
      let text = b.dataset.i1;
      if (second && b.dataset.i2) {
        text = b.dataset.i2;
        second = false;
        syncLabels();
      }
      insert(text);
    }
    render();
  });

  document.getElementById("clear-history").addEventListener("click", () => {
    history.length = 0;
    renderHistory();
  });

  const KEYMAP = { "+": "+", "-": "−", "*": "×", "/": "÷", "^": "^", "(": "(", ")": ")", "!": "!", "%": "%", p: "π", e: "e" };

  document.addEventListener("keydown", (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    if (/^[0-9.]$/.test(k)) insert(k);
    else if (k in KEYMAP) insert(KEYMAP[k]);
    else if (k === "Enter" || k === "=") evalExpr();
    else if (k === "Backspace") backspace();
    else if (k === "Escape" || k === "Delete") runAction("clear");
    else return;
    e.preventDefault();
    render();
  });

  renderHistory();
  render();
}
