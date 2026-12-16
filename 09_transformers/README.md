# 09_transformers

트랜스포머 기반 NLP 파이프라인 4종(문장 유사도, 감정 분석, 텍스트 생성, 요약+번역) 실습입니다. (강의 페이지 `transformers.html` 요약)

## 배운 내용
| 주제 | 방법 | 영어 모델 |
|---|---|---|
| 문장 유사도 | `SentenceTransformer.encode`로 임베딩 → `util.pytorch_cos_sim` 코사인 유사도 | `all-MiniLM-L6-v2` (384차원) |
| 감정 분석 | `pipeline("sentiment-analysis")` → label(POSITIVE/NEGATIVE)과 score(softmax 확률) | 기본 모델 |
| 텍스트 생성 | `pipeline("text-generation")`, `max_new_tokens` | `gpt2` |
| 요약 | `pipeline("summarization")`, `min_length`/`max_length`/`do_sample=False` | `t5-small` |
| 번역 | 요약 결과를 `deep-translator`의 `MyMemoryTranslator`로 한국어 번역 | - |

- `pipeline()`은 태스크 이름만 주면 전처리, 모델, 후처리를 묶어 실행해 준다.
- T5는 인코더-디코더 구조이고 입력에 task prefix를 쓰는 모델이다.

## 한국어 버전 (`kor/`)
영어 실습을 한국어 모델로 교체한 파일이다.
- 유사도 `jhgan/ko-sroberta-multitask`, 감정 `tabularisai/multilingual-sentiment-analysis`, 생성 `skt/kogpt2-base-v2`, 요약 `eenzeenee/t5-base-korean-summarization`.

## 파일
- `eng/v09_01 ~ v09_05_sen_en_*.py`: 영어 (유사도, 감정, 생성, 요약, 요약+번역)
- `kor/v09_01 ~ v09_05_sen_kor_*.py`: 한국어 (같은 구성)

## 주의할 점
- 설치: `pip install "transformers<5" "sentence-transformers<6"`, 번역은 `pip install deep-translator`. (버전 고정 권장)
- 영어 전용 모델에 한국어를 넣으면 품질이 떨어진다. GPT-2는 사실성을 보장하지 않는다.
- 첫 실행 때 모델을 내려받아 캐시한다. (gpt2 약 500MB, t5-small 약 240MB)
- 번역: 강의장 IP가 GoogleTranslator에서 `TooManyRequests`로 막혀 MyMemoryTranslator로 바꿨다. IP당 하루 5,000자 제한이 있고, 언어 코드는 `'en-US'`/`'ko-KR'` 형식이어야 한다.
