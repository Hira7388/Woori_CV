const resultEl = document.getElementById("result");
const historyEl = document.getElementById("history");
const SYMBOL = { "+": "+", "-": "−", "*": "×", "/": "÷" };

let current = "0";     // 입력 중인 숫자 (문자열)
let previous = null;   // 앞 피연산자 (숫자)
let operator = null;   // 대기 중인 연산자
let justEvaluated = false;
let error = false;

function compute(a, op, b) {
  switch (op) {
    case "+": return a + b;
    case "-": return a - b;
    case "*": return a * b;
    case "/": return b === 0 ? NaN : a / b;
  }
}

function format(n) {
  if (!isFinite(n)) return "오류";
  // 부동소수점 오차 제거 (0.1 + 0.2 → 0.3)
  return String(parseFloat(n.toPrecision(12)));
}

function render() {
  resultEl.textContent = current;
  historyEl.textContent =
    operator !== null ? `${format(previous)} ${SYMBOL[operator]}` : "";
}

function reset() {
  current = "0"; previous = null; operator = null;
  justEvaluated = false; error = false;
}

function inputDigit(d) {
  if (error) reset();
  if (justEvaluated) { current = "0"; justEvaluated = false; }
  if (current.replace(/[-.]/g, "").length >= 15) return;
  current = current === "0" ? d : current === "-0" ? "-" + d : current + d;
}

function inputDecimal() {
  if (error) reset();
  if (justEvaluated) { current = "0"; justEvaluated = false; }
  if (!current.includes(".")) current += ".";
}

function chooseOperator(op) {
  if (error) return;
  if (operator !== null && !justEvaluated && current !== "" ) {
    // 연속 계산: 5 + 3 + → 8 +
    const r = compute(previous, operator, parseFloat(current));
    if (!isFinite(r)) return showError();
    previous = parseFloat(format(r));
  } else {
    previous = parseFloat(current);
  }
  operator = op;
  current = "0";
  justEvaluated = false;
  // 연산자만 바꾸는 경우를 위해 직전 입력이 없으면 앞 값 유지
}

function equals() {
  if (error || operator === null) return;
  const b = parseFloat(current);
  const r = compute(previous, operator, b);
  historyEl.textContent = `${format(previous)} ${SYMBOL[operator]} ${format(b)} =`;
  if (!isFinite(r)) return showError(true);
  current = format(r);
  previous = null;
  operator = null;
  justEvaluated = true;
  resultEl.textContent = current;
}

function showError(keepHistory) {
  error = true;
  current = "0으로 나눌 수 없음";
  previous = null; operator = null;
  resultEl.textContent = current;
  if (!keepHistory) historyEl.textContent = "";
}

function backspace() {
  if (error) return reset();
  if (justEvaluated) return;
  current = current.length > 1 && !(current.length === 2 && current[0] === "-")
    ? current.slice(0, -1) : "0";
}

function percent() {
  if (error) return;
  current = format(parseFloat(current) / 100);
}

function toggleSign() {
  if (error || current === "0") return;
  current = current.startsWith("-") ? current.slice(1) : "-" + current;
}

document.querySelector(".keys").addEventListener("click", (e) => {
  const btn = e.target.closest("button");
  if (!btn) return;
  const { action, value } = btn.dataset;
  switch (action) {
    case "digit": inputDigit(value); break;
    case "decimal": inputDecimal(); break;
    case "operator": chooseOperator(value); break;
    case "equals": equals(); return;
    case "clear": reset(); break;
    case "backspace": backspace(); break;
    case "percent": percent(); break;
    case "sign": toggleSign(); break;
  }
  if (!error) render(); else resultEl.textContent = current;
});

// 키보드 입력
document.addEventListener("keydown", (e) => {
  const k = e.key;
  if (/^\d$/.test(k)) inputDigit(k);
  else if (k === "." || k === ",") inputDecimal();
  else if ("+-*/".includes(k)) chooseOperator(k);
  else if (k === "Enter" || k === "=") { e.preventDefault(); equals(); return; }
  else if (k === "Backspace") backspace();
  else if (k === "Escape") reset();
  else if (k === "%") percent();
  else return;
  if (!error) render(); else resultEl.textContent = current;
});

render();
