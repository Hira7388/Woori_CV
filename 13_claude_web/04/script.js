// ===== 요율 상수 (연도가 바뀌면 여기만 고친다) =====
// 출처: 웹 검색(블로그/계산기 사이트). 공식 고시 원문은 확인하지 못함.
const RATES = {
  year: 2026,
  pension: 0.0475,          // 국민연금 근로자 부담 4.75% (보험료율 9.5%의 절반)
  pensionMax: 6590000,      // 기준소득월액 상한. 637만 원이라는 출처도 있어 미확인
  pensionMin: 400000,       // 기준소득월액 하한. 미확인(40만 원 출처 1곳)
  health: 0.0719 / 2,       // 건강보험 근로자 부담 (보험료율 7.19%의 절반)
  longTerm: 0.1314,         // 장기요양: 건강보험료의 13.14%
  employment: 0.009,        // 고용보험 근로자 부담 0.9%
  localTax: 0.1,            // 지방소득세: 소득세의 10%
};
// 건강보험 보수월액 상·하한은 반영하지 않음 (미확인)

// 소득세 구간: [과세표준 상한, 세율, 누진공제]
const TAX_BRACKETS = [
  [14000000, 0.06, 0],
  [50000000, 0.15, 1260000],
  [88000000, 0.24, 5760000],
  [150000000, 0.35, 15440000],
  [300000000, 0.38, 19940000],
  [500000000, 0.40, 25940000],
  [1000000000, 0.42, 35940000],
  [Infinity, 0.45, 65940000],
];

// ===== 계산 =====
const floor10 = (n) => Math.floor(n / 10) * 10;

function earnedIncomeDeduction(annual) {
  let d;
  if (annual <= 5000000) d = annual * 0.7;
  else if (annual <= 15000000) d = 3500000 + (annual - 5000000) * 0.4;
  else if (annual <= 45000000) d = 7500000 + (annual - 15000000) * 0.15;
  else if (annual <= 100000000) d = 12000000 + (annual - 45000000) * 0.05;
  else d = 14750000 + (annual - 100000000) * 0.02;
  return Math.min(d, 20000000);
}

function earnedTaxCreditLimit(annual) {
  if (annual <= 33000000) return 740000;
  if (annual <= 70000000) return Math.max(740000 - (annual - 33000000) * 0.008, 660000);
  return Math.max(660000 - (annual - 70000000) * 0.5, 500000);
}

function childCredit(kids) {
  // 월 기준 근사: 1명 12,500 / 2명 29,160 / 3명 이상 29,160 + 25,000씩 (간이세액표 안내값 근사, 미확인)
  if (kids <= 0) return 0;
  if (kids === 1) return 12500 * 12;
  return (29160 + (kids - 2) * 25000) * 12;
}

function calculate({ monthlyGross, nontax, family, kids }) {
  const taxable = Math.max(monthlyGross - nontax, 0);

  const pensionBase = taxable === 0 ? 0 : Math.min(Math.max(taxable, RATES.pensionMin), RATES.pensionMax);
  const pension = floor10(pensionBase * RATES.pension);
  const health = floor10(taxable * RATES.health);
  const longTerm = floor10(health * RATES.longTerm);
  const employment = floor10(taxable * RATES.employment);

  const annual = taxable * 12;
  const taxBase = Math.max(
    annual
      - earnedIncomeDeduction(annual)
      - 1500000 * family
      - pension * 12
      - (health + longTerm + employment) * 12,
    0
  );

  let tax = 0;
  for (const [limit, rate, deduction] of TAX_BRACKETS) {
    if (taxBase <= limit) { tax = taxBase * rate - deduction; break; }
  }
  const credit = Math.min(tax <= 1300000 ? tax * 0.55 : 715000 + (tax - 1300000) * 0.3, earnedTaxCreditLimit(annual));
  const incomeTax = floor10(Math.max(tax - credit - childCredit(kids), 0) / 12);
  const localTax = floor10(incomeTax * RATES.localTax);

  const items = [
    { name: "국민연금", amount: pension },
    { name: "건강보험", amount: health },
    { name: "장기요양보험", amount: longTerm },
    { name: "고용보험", amount: employment },
    { name: "소득세", amount: incomeTax },
    { name: "지방소득세", amount: localTax },
  ];
  const deduction = items.reduce((s, i) => s + i.amount, 0);
  return { items, deduction, net: monthlyGross - deduction, gross: monthlyGross };
}

// ===== 화면 =====
const $ = (id) => document.getElementById(id);
const won = (n) => Math.round(n).toLocaleString("ko-KR") + "원";
const parse = (v) => parseInt(String(v).replace(/[^\d]/g, ""), 10) || 0;

const form = $("form");

function koreanUnit(n) {
  if (n <= 0) return "";
  const eok = Math.floor(n / 100000000);
  const man = Math.floor((n % 100000000) / 10000);
  return [eok ? `${eok.toLocaleString("ko-KR")}억` : "", man ? `${man.toLocaleString("ko-KR")}만` : ""]
    .filter(Boolean).join(" ") + (n % 10000 === 0 ? " 원" : "");
}

function render() {
  const mode = form.mode.value;
  const input = parse($("salary").value);
  const monthlyGross = mode === "yearly" ? Math.floor(input / 12) : input;
  const nontaxRaw = parse($("nontax").value);
  const nontax = Math.min(nontaxRaw, monthlyGross);

  const family = Math.max(parse($("family").value), 1);
  const kids = Math.min(parse($("kids").value), Math.max(family - 1, 0));

  $("salaryLabel").textContent = mode === "yearly" ? "세전 연봉" : "세전 월급";
  $("salaryHint").textContent = input
    ? (mode === "yearly" ? `${koreanUnit(input)} · 월 ${won(monthlyGross)}` : koreanUnit(input))
    : "금액을 입력해 주세요.";
  $("nontaxHint").textContent = nontaxRaw > monthlyGross && monthlyGross > 0
    ? "비과세액이 월급보다 커서 월급 금액으로 계산했습니다."
    : "식대 등 세금과 보험료가 붙지 않는 금액입니다.";
  if (parse($("kids").value) !== kids) $("kids").value = kids;

  const r = calculate({ monthlyGross, nontax, family, kids });

  $("net").textContent = won(r.net);
  $("net2").textContent = won(r.net);
  $("gross").textContent = won(r.gross);
  $("deduct").textContent = "−" + won(r.deduction);
  $("netYear").textContent = won(r.net * 12);
  $("netSub").textContent = r.gross
    ? `월급의 ${((r.net / r.gross) * 100).toFixed(1)}%가 통장에 들어옵니다.`
    : "세전 급여를 입력하면 결과가 나옵니다.";

  const max = Math.max(...r.items.map((i) => i.amount), 1);
  $("lines").innerHTML = r.items.map((i) => `
    <li>
      <div class="row"><span class="name">${i.name}</span><span class="leader"></span><span class="amt">−${won(i.amount)}</span></div>
      <div class="bar" aria-hidden="true"><i style="width:${(i.amount / max) * 100}%"></i></div>
      <p class="pct">월급의 ${r.gross ? ((i.amount / r.gross) * 100).toFixed(2) : "0.00"}%</p>
    </li>`).join("");
}

// 금액 입력: 쉼표 자동 삽입
for (const id of ["salary", "nontax"]) {
  $(id).addEventListener("input", (e) => {
    const n = parse(e.target.value);
    e.target.value = e.target.value === "" ? "" : n.toLocaleString("ko-KR");
    render();
  });
}
for (const id of ["family", "kids"]) {
  $(id).addEventListener("input", (e) => { e.target.value = e.target.value.replace(/[^\d]/g, ""); render(); });
  $(id).addEventListener("blur", () => {
    if (id === "family" && parse($("family").value) < 1) $("family").value = 1;
    render();
  });
}

document.querySelectorAll(".stepper button").forEach((btn) => {
  btn.addEventListener("click", () => {
    const target = $(btn.parentElement.dataset.for);
    const min = target.id === "family" ? 1 : 0;
    target.value = Math.max(parse(target.value) + Number(btn.dataset.step), min);
    render();
  });
});

form.addEventListener("change", render);
form.addEventListener("submit", (e) => e.preventDefault());
render();
