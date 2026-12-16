# 07_groq

Groq 무료 API로 LLM을 호출하고 챗봇을 만드는 실습입니다. (강의 페이지 `claude-api.html` 요약)

## 배운 내용
- `Groq(api_key=...)` 클라이언트와 `client.chat.completions.create(model, messages)` 호출 구조.
- `messages`에 `system` / `user` / `assistant` 역할을 쌓아 문맥을 유지한다. 모델 자체는 대화를 기억하지 못하므로 매번 전체 이력을 보내야 하고, 대화가 길수록 토큰 사용량이 늘어난다.
- `temperature`(0~2)로 응답의 무작위성을 조절하고, 시스템 프롬프트는 `messages` 맨 앞에 둔다.
- 사용 모델: `openai/gpt-oss-20b`.

## 진행 순서
1. console.groq.com에서 API Key 생성 (생성 직후 한 번만 표시됨).
2. `.env`에 `GROQ_API_KEY`로 저장하고 `.gitignore`에 `.env` 추가.
3. `pip install groq python-dotenv` 후 기본 호출 실행.
4. `while` 루프로 입력을 받아 대화를 누적하는 챗봇 작성, `exit` 입력 시 종료.
5. 과제: 챗봇 프로젝트 제작 (requirements.txt와 README 포함, `.env`는 올리지 않음).

## 파일
| 파일 | 내용 |
|---|---|
| `v07_02_basic_call.py` | 기본 호출 |
| `v07_03_chatbot_1.py`, `v07_03_chatbot_2.py` | 대화 이력을 쌓는 챗봇 |
| `v07_04_chatbot_lab.py` | 챗봇 실습 |

## 주의할 점
- 키를 코드에 직접 쓰지 않는다. 노출되면 즉시 Revoke 후 재발급.
- 무료 사용이라 분당 호출 한도가 있다.
- 실행 환경은 `llm` (`pip install groq python-dotenv termcolor`).
