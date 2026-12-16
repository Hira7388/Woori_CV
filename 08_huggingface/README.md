# 08_huggingface

HuggingFace Inference로 LLM 채팅과 텍스트-이미지 생성을 호출하는 실습입니다. (강의 페이지 `huggingface.html` 요약)

## 배운 내용
- `InferenceClient(provider="auto", api_key=HF_TOKEN)`: 모델마다 서비스 서버(provider)가 다르므로 `auto`로 자동 선택한다. 모델명 뒤에 `:novita`처럼 접미사를 붙여 provider를 지정할 수도 있다.
- LLM: `client.chat.completions.create(model, messages)` (DeepSeek-V3.2).
- 이미지: `client.text_to_image(prompt, model="black-forest-labs/FLUX.1-dev")`가 PIL 이미지를 돌려주고 `image.save()`로 저장한다.

## 진행 순서
1. huggingface.co/settings/tokens에서 Read 토큰을 만들어 `.env`에 `HF_TOKEN`으로 저장.
2. `pip install huggingface_hub python-dotenv`.
3. LLM 호출 → 그 답변을 프롬프트로 이미지 생성.
4. 과제: 위 두 기능을 합친 결과물 제작.

## 파일
| 파일 | 내용 |
|---|---|
| `v08_02_llm.py` | DeepSeek-V3.2 채팅 호출 |
| `v08_03_tti.py` | FLUX.1-dev 이미지 생성 |

## 주의할 점
- 토큰은 `.env`에만 두고 git에 올리지 않는다.
- FLUX.1-dev 생성은 무료 서버 기준 1~3분 걸릴 수 있고, 최대 1024x1024.
- 프롬프트는 영어가 품질이 좋다고 안내됨.
- 모델 ID는 HuggingFace 사이트에서 정확한 이름을 확인해서 쓴다.
- 생성된 이미지(`tti_result*.jpg`)는 repo에 올리지 않는다.
