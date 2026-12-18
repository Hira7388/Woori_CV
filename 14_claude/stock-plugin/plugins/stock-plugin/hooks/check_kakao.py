"""카카오톡 나챗방 전송 전 검사. 어기면 exit 2로 전송을 막는다."""
import json
import sys

MAX_LEN = 200
DISCLAIMER = "※ 투자 추천 아님"
REQUIRED = ["📈 오늘 증시", "▪ KOSPI", "▪ KOSDAQ", DISCLAIMER]
FORBIDDEN = ["매수", "매도", "사라", "팔라", "추천"]


def check(message: str) -> list[str]:
    problems = []
    if len(message) > MAX_LEN:
        problems.append(f"{len(message)}자: {MAX_LEN}자 이하여야 한다")
    for token in REQUIRED:
        if token not in message:
            problems.append(f"필수 문구 없음: {token}")
    body = "\n".join(l for l in message.splitlines() if DISCLAIMER not in l)
    for word in FORBIDDEN:
        if word in body:
            problems.append(f"금지어 포함: {word}")
    return problems


def main() -> int:
    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    message = data.get("tool_input", {}).get("message", "")
    problems = check(message)
    if problems:
        text = "카톡 전송 차단: " + "; ".join(problems) + "\n"
        sys.stderr.buffer.write(text.encode("utf-8"))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
