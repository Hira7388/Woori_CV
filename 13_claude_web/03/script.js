"use strict";

/* ==========================================================
 * 1. 계산 로직 (DOM과 무관, Node에서도 검증 가능)
 *    입력이 잘못되면 { errors: { 필드명: 메시지 } }를 돌려준다.
 * ========================================================== */

const MAX_MONEY = 1e13; // 10조 원
const INCOME_TAX_RATE = 0.154; // 이자소득세 15.4% (소득세 14% + 지방소득세 1.4%)
const VAT_RATE = 10;

function isNum(v) {
  return typeof v === "number" && Number.isFinite(v);
}

// 범위 검사. 문제가 있으면 errors[key]에 안내 문구를 넣는다.
function rangeCheck(errors, key, v, { min, max, minExclusive = false, integer = false }) {
  if (!isNum(v)) {
    errors[key] = "값을 입력해 주세요.";
  } else if (integer && !Number.isInteger(v)) {
    errors[key] = "정수로 입력해 주세요.";
  } else if (minExclusive ? v <= min : v < min) {
    errors[key] = minExclusive ? `${min.toLocaleString("ko-KR")}보다 커야 해요.` : `${min.toLocaleString("ko-KR")} 이상이어야 해요.`;
  } else if (v > max) {
    errors[key] = `${max.toLocaleString("ko-KR")} 이하로 입력해 주세요.`;
  }
}

function hasErrors(errors) {
  return Object.keys(errors).length > 0;
}

// 대출 상환: 원리금균등(equalPayment) / 원금균등(equalPrincipal) / 만기일시(bullet)
function calcLoan({ principal, annualRate, months, method }) {
  const errors = {};
  rangeCheck(errors, "principal", principal, { min: 0, max: MAX_MONEY, minExclusive: true });
  rangeCheck(errors, "rate", annualRate, { min: 0, max: 100 });
  rangeCheck(errors, "months", months, { min: 1, max: 600, integer: true });
  if (hasErrors(errors)) return { errors };

  const r = annualRate / 100 / 12; // 월 이율
  const rows = [];
  let balance = principal;

  // 원리금균등의 월 상환액 (이율 0%이면 단순 분할)
  const level = r === 0 ? principal / months : (principal * r * Math.pow(1 + r, months)) / (Math.pow(1 + r, months) - 1);

  for (let m = 1; m <= months; m++) {
    const interest = balance * r;
    let principalPay;
    if (method === "equalPrincipal") principalPay = principal / months;
    else if (method === "bullet") principalPay = m === months ? balance : 0;
    else principalPay = level - interest;

    // 마지막 회차는 남은 잔금을 모두 갚아 부동소수점 오차를 없앤다.
    if (m === months) principalPay = balance;

    balance -= principalPay;
    rows.push({ month: m, payment: principalPay + interest, principal: principalPay, interest, balance: m === months ? 0 : balance });
  }

  const totalInterest = rows.reduce((sum, row) => sum + row.interest, 0);
  return {
    rows,
    principal,
    totalInterest,
    totalPayment: principal + totalInterest,
    firstPayment: rows[0].payment,
    lastPayment: rows[rows.length - 1].payment,
  };
}

// 예금(lump, 목돈 예치) / 적금(monthly, 매월 납입). 적금은 매월 초에 납입한다고 본다.
function calcDeposit({ kind, amount, annualRate, months, interestType, taxed }) {
  const errors = {};
  rangeCheck(errors, "amount", amount, { min: 0, max: MAX_MONEY, minExclusive: true });
  rangeCheck(errors, "rate", annualRate, { min: 0, max: 100 });
  rangeCheck(errors, "months", months, { min: 1, max: 600, integer: true });
  if (hasErrors(errors)) return { errors };

  const r = annualRate / 100;
  const i = r / 12;
  const simple = interestType === "simple";
  let principal;
  let interest;

  if (kind === "lump") {
    principal = amount;
    interest = simple ? (amount * r * months) / 12 : amount * (Math.pow(1 + i, months) - 1);
  } else {
    principal = amount * months;
    if (simple) {
      // k번째 납입금은 (months - k + 1)개월 동안 이자가 붙는다.
      interest = (amount * i * months * (months + 1)) / 2;
    } else {
      const fv = i === 0 ? amount * months : (amount * (1 + i) * (Math.pow(1 + i, months) - 1)) / i;
      interest = fv - principal;
    }
  }

  const interestR = Math.round(interest);
  const tax = taxed ? Math.round(interest * INCOME_TAX_RATE) : 0;
  return {
    principal,
    interest: interestR,
    tax,
    netInterest: interestR - tax,
    maturity: principal + interestR - tax,
  };
}

// 복리 투자: 월복리, 적립금은 매월 말 납입
function calcCompound({ initial, monthly, annualRate, years }) {
  const errors = {};
  rangeCheck(errors, "initial", initial, { min: 0, max: MAX_MONEY });
  rangeCheck(errors, "monthly", monthly, { min: 0, max: MAX_MONEY });
  rangeCheck(errors, "rate", annualRate, { min: 0, max: 100 });
  rangeCheck(errors, "years", years, { min: 1, max: 50, integer: true });
  if (!errors.initial && !errors.monthly && initial === 0 && monthly === 0) {
    errors.monthly = "초기 금액과 월 적립금이 모두 0이에요.";
  }
  if (hasErrors(errors)) return { errors };

  const i = annualRate / 100 / 12;
  let balance = initial;
  const yearly = [];
  for (let m = 1; m <= years * 12; m++) {
    balance = balance * (1 + i) + monthly;
    if (m % 12 === 0) {
      yearly.push({ year: m / 12, balance, contributed: initial + monthly * m });
    }
  }

  if (balance >= 1e15) {
    return { errors: { rate: "결과가 너무 커서 표시할 수 없어요. 수익률이나 기간을 줄여 주세요." } };
  }

  const contributed = initial + monthly * years * 12;
  return { yearly, final: balance, contributed, gain: balance - contributed };
}

// 부가세: supply(공급가액 기준) / total(합계금액 기준). 원 단위로 맞춰 합계가 어긋나지 않게 한다.
function calcVat({ mode, amount }) {
  const errors = {};
  rangeCheck(errors, "amount", amount, { min: 0, max: MAX_MONEY, minExclusive: true });
  if (hasErrors(errors)) return { errors };

  if (mode === "total") {
    const supply = Math.round(amount / (1 + VAT_RATE / 100));
    return { supply, vat: amount - supply, total: amount };
  }
  const vat = Math.round((amount * VAT_RATE) / 100);
  return { supply: amount, vat, total: amount + vat };
}

// 할인율
function calcDiscount({ price, rate }) {
  const errors = {};
  rangeCheck(errors, "price", price, { min: 0, max: MAX_MONEY, minExclusive: true });
  rangeCheck(errors, "rate", rate, { min: 0, max: 100 });
  if (hasErrors(errors)) return { errors };

  const discount = Math.round((price * rate) / 100);
  return { price, discount, final: price - discount };
}

// 숫자를 "1억 2,345만원" 형태로 읽어 준다.
function koreanAmount(n) {
  if (!isNum(n) || n <= 0) return "";
  const units = [[1e12, "조"], [1e8, "억"], [1e4, "만"]];
  let rest = Math.floor(n);
  const parts = [];
  for (const [size, label] of units) {
    const q = Math.floor(rest / size);
    if (q > 0) {
      parts.push(q.toLocaleString("ko-KR") + label);
      rest -= q * size;
    }
  }
  if (rest > 0 || parts.length === 0) parts.push(rest.toLocaleString("ko-KR"));
  return parts.join(" ") + "원";
}

function won(n) {
  const r = Math.round(n);
  return (r === 0 ? 0 : r).toLocaleString("ko-KR") + "원";
}

function percent(n, digits = 1) {
  return n.toLocaleString("ko-KR", { maximumFractionDigits: digits }) + "%";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { calcLoan, calcDeposit, calcCompound, calcVat, calcDiscount, koreanAmount, won };
}

/* ==========================================================
 * 2. 화면 (브라우저에서만 실행)
 * ========================================================== */

function statHtml(label, value) {
  return `<div class="stat"><dt>${label}</dt><dd>${value}</dd></div>`;
}

function heroHtml(label, value, sub) {
  return `<div class="hero"><p class="hero-label">${label}</p><p class="hero-value">${value}</p>${sub ? `<p class="hero-sub">${sub}</p>` : ""}</div>`;
}

function renderLoan(res, input) {
  const labels = {
    equalPayment: ["월 상환액", "매달 같은 금액을 갚아요"],
    equalPrincipal: ["첫 달 상환액", `마지막 달에는 ${won(res.lastPayment)}으로 줄어들어요`],
    bullet: ["매월 이자", `만기에 원금 ${won(res.principal)}을 한 번에 갚아요`],
  };
  const [label, sub] = labels[input.method];
  const principalPct = (res.principal / res.totalPayment) * 100;
  const interestPct = 100 - principalPct;

  const body = res.rows
    .map((r) => `<tr><td>${r.month}</td><td>${won(r.payment)}</td><td>${won(r.principal)}</td><td>${won(r.interest)}</td><td>${won(r.balance)}</td></tr>`)
    .join("");

  return `
    ${heroHtml(label, won(res.firstPayment), sub)}
    <dl class="stats">
      ${statHtml("총 이자", won(res.totalInterest))}
      ${statHtml("총 상환액", won(res.totalPayment))}
      ${statHtml("대출 원금", won(res.principal))}
    </dl>
    <div>
      <p class="ratio-title">상환액 구성</p>
      <div class="ratio-bar" role="img" aria-label="원금 ${percent(principalPct)}, 이자 ${percent(interestPct)}">
        <span class="principal" style="width:${principalPct}%"></span>
        <span class="interest" style="width:${interestPct}%"></span>
      </div>
      <ul class="legend">
        <li>원금 ${percent(principalPct)}</li>
        <li class="is-interest">이자 ${percent(interestPct)}</li>
      </ul>
    </div>
    <details>
      <summary>월별 상환표 (${res.rows.length}회)</summary>
      <div class="table-wrap">
        <table>
          <thead><tr><th>회차</th><th>상환액</th><th>원금</th><th>이자</th><th>잔금</th></tr></thead>
          <tbody>${body}</tbody>
        </table>
      </div>
    </details>`;
}

function renderDeposit(res, input) {
  const taxed = input.taxed;
  return `
    ${heroHtml(taxed ? "세후 만기 수령액" : "만기 수령액", won(res.maturity), `${input.months}개월 후, ${input.interestType === "simple" ? "단리" : "월복리"} 기준`)}
    <dl class="stats">
      ${statHtml("납입 원금", won(res.principal))}
      ${statHtml("세전 이자", won(res.interest))}
      ${statHtml("이자소득세 (15.4%)", taxed ? "-" + won(res.tax) : "적용 안 함")}
      ${statHtml("세후 이자", won(res.netInterest))}
    </dl>`;
}

// 연도별 잔액 막대 그래프 (SVG 직접 그리기)
function chartSvg(yearly) {
  const W = 640;
  const H = 260;
  const padTop = 28;
  const padBottom = 30;
  const padX = 8;
  const max = Math.max(...yearly.map((d) => d.balance));
  const n = yearly.length;
  const slot = (W - padX * 2) / n;
  const barW = Math.max(2, slot * 0.68);
  const plotH = H - padTop - padBottom;

  let bars = "";
  yearly.forEach((d, idx) => {
    const x = padX + idx * slot + (slot - barW) / 2;
    const hc = (d.contributed / max) * plotH;
    const hg = Math.max(0, ((d.balance - d.contributed) / max) * plotH);
    const yc = padTop + plotH - hc;
    bars += `<rect class="bar-contributed" x="${x.toFixed(1)}" y="${yc.toFixed(1)}" width="${barW.toFixed(1)}" height="${hc.toFixed(1)}" rx="2"/>`;
    bars += `<rect class="bar-gain" x="${x.toFixed(1)}" y="${(yc - hg).toFixed(1)}" width="${barW.toFixed(1)}" height="${hg.toFixed(1)}" rx="2"/>`;
  });

  // x축 라벨: 첫 해, 가운데, 마지막 해
  const marks = [...new Set([0, Math.floor((n - 1) / 2), n - 1])];
  const labels = marks
    .map((idx) => {
      const x = padX + idx * slot + slot / 2;
      const anchor = idx === 0 ? "start" : idx === n - 1 ? "end" : "middle";
      const lx = idx === 0 ? padX : idx === n - 1 ? W - padX : x;
      return `<text x="${lx.toFixed(1)}" y="${H - 8}" text-anchor="${anchor}">${yearly[idx].year}년</text>`;
    })
    .join("");

  const top = `<text x="${W - padX}" y="18" text-anchor="end">${koreanAmount(Math.round(max))}</text>`;
  return `<svg class="chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="연도별 투자 잔액 그래프. ${n}년 뒤 ${won(max)}">${bars}${labels}${top}</svg>`;
}

function renderCompound(res, input) {
  const rows = res.yearly
    .map((d) => `<tr><td>${d.year}년</td><td>${won(d.contributed)}</td><td>${won(d.balance - d.contributed)}</td><td>${won(d.balance)}</td></tr>`)
    .join("");
  const returnPct = res.contributed > 0 ? percent((res.gain / res.contributed) * 100) : "-";

  return `
    ${heroHtml(`${input.years}년 후 최종 금액`, won(res.final), `연 ${input.annualRate}% 월복리 기준`)}
    <dl class="stats">
      ${statHtml("총 납입 원금", won(res.contributed))}
      ${statHtml("투자 수익", won(res.gain))}
      ${statHtml("수익률", returnPct)}
    </dl>
    <div>
      <p class="ratio-title">연도별 잔액</p>
      ${chartSvg(res.yearly)}
      <ul class="legend">
        <li>납입 원금</li>
        <li class="is-gain">투자 수익</li>
      </ul>
    </div>
    <details>
      <summary>연도별 표</summary>
      <div class="table-wrap">
        <table>
          <thead><tr><th>연도</th><th>납입 원금</th><th>수익</th><th>잔액</th></tr></thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    </details>`;
}

function renderVat(res, input) {
  return `
    ${heroHtml("합계금액", won(res.total), "공급가액 + 부가세(10%)")}
    <dl class="stats">
      ${statHtml("공급가액", won(res.supply))}
      ${statHtml("부가세", won(res.vat))}
    </dl>`;
}

function renderDiscount(res, input) {
  return `
    ${heroHtml("할인 판매가", won(res.final), `${input.rate}% 할인`)}
    <dl class="stats">
      ${statHtml("정가", won(res.price))}
      ${statHtml("할인 금액", "-" + won(res.discount))}
    </dl>`;
}

function initUI() {
  const forms = document.querySelectorAll("form[data-calc]");

  // 폼에서 값을 읽는다. 금액 입력은 쉼표를 빼고, 빈 값은 NaN으로 돌려준다.
  function num(form, name) {
    const el = form.elements[name];
    if (el.hasAttribute("data-money")) {
      const digits = el.value.replace(/\D/g, "");
      return digits === "" ? NaN : Number(digits);
    }
    return el.valueAsNumber;
  }

  const configs = {
    loan: {
      read: (f) => ({ principal: num(f, "principal"), annualRate: num(f, "rate"), months: num(f, "months"), method: f.elements.method.value }),
      calc: calcLoan,
      render: renderLoan,
    },
    deposit: {
      read: (f) => ({
        kind: f.elements.kind.value,
        amount: num(f, "amount"),
        annualRate: num(f, "rate"),
        months: num(f, "months"),
        interestType: f.elements.interestType.value,
        taxed: f.elements.taxed.checked,
      }),
      calc: calcDeposit,
      render: renderDeposit,
      before: (f, input) => {
        document.getElementById("deposit-amount-label").textContent = input.kind === "lump" ? "예치 금액" : "월 납입액";
      },
    },
    compound: {
      read: (f) => ({ initial: num(f, "initial"), monthly: num(f, "monthly"), annualRate: num(f, "rate"), years: num(f, "years") }),
      calc: calcCompound,
      render: renderCompound,
    },
    vat: {
      read: (f) => ({ mode: f.elements.mode.value, amount: num(f, "amount") }),
      calc: calcVat,
      render: renderVat,
      before: (f, input) => {
        document.getElementById("vat-amount-label").textContent = input.mode === "total" ? "합계금액 (부가세 포함)" : "공급가액";
      },
    },
    discount: {
      read: (f) => ({ price: num(f, "price"), rate: num(f, "rate") }),
      calc: calcDiscount,
      render: renderDiscount,
    },
  };

  function update(form) {
    const cfg = configs[form.dataset.calc];
    const input = cfg.read(form);
    if (cfg.before) cfg.before(form, input);

    // 금액 입력 아래에 "1억 2,345만원" 같은 읽기 표시
    form.querySelectorAll("[data-hint]").forEach((hint) => {
      hint.textContent = koreanAmount(num(form, hint.dataset.hint));
    });

    const res = cfg.calc(input);
    const errors = res.errors || {};

    form.querySelectorAll("[data-error]").forEach((p) => {
      const key = p.dataset.error;
      p.textContent = errors[key] || "";
      const field = form.elements[key];
      if (field) field.setAttribute("aria-invalid", errors[key] ? "true" : "false");
    });

    const results = form.querySelector("[data-results]");
    results.innerHTML = res.errors ? `<p class="empty">입력값을 확인해 주세요.</p>` : cfg.render(res, input);
  }

  // 금액 입력: 숫자만 남기고 천 단위 쉼표를 넣되, 커서 위치는 유지한다.
  function formatMoneyInput(el) {
    const pos = el.selectionStart ?? el.value.length;
    const digitsBefore = el.value.slice(0, pos).replace(/\D/g, "").length;
    const digits = el.value.replace(/\D/g, "").slice(0, 14).replace(/^0+(?=\d)/, "");
    el.value = digits ? Number(digits).toLocaleString("ko-KR") : "";

    let count = 0;
    let newPos = 0;
    while (newPos < el.value.length && count < digitsBefore) {
      if (/\d/.test(el.value[newPos])) count++;
      newPos++;
    }
    el.setSelectionRange(newPos, newPos);
  }

  forms.forEach((form) => {
    form.addEventListener("submit", (e) => e.preventDefault());
    form.addEventListener("input", (e) => {
      if (e.target.hasAttribute && e.target.hasAttribute("data-money")) formatMoneyInput(e.target);
      update(form);
    });
    form.addEventListener("change", () => update(form));
    update(form);
  });

  // 탭 전환 (좌우 방향키 지원)
  const tabs = [...document.querySelectorAll(".tab")];
  function selectTab(tab) {
    tabs.forEach((t) => {
      const on = t === tab;
      t.classList.toggle("is-active", on);
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach((tab, idx) => {
    tab.addEventListener("click", () => selectTab(tab));
    tab.addEventListener("keydown", (e) => {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      const next = tabs[(idx + (e.key === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length];
      selectTab(next);
      next.focus();
    });
  });
}

if (typeof document !== "undefined") initUI();
