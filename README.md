# Woori_CV

Python 기초, 데이터 수집, YOLO(ultralytics)를 배우며 만든 실습 코드 모음입니다.

## 구성
| 폴더 | 내용 |
|---|---|
| `03_python/` | Python 기초 (변수, 반복문, 함수, 클래스, 라이브러리 등) |
| `04_data/` | OpenCV 캡처, 이미지 증강, 스케줄 실습 |
| `05_yolo/01_basic/` | YOLO 분류·검출·포즈·세그멘테이션, 스트림 처리, 표정 분류 모델 학습 |
| `05_yolo/02_advance/` | 객체 추적, 히트맵, 알람, 블러, 거리 계산 |
| `06_openapi/` | 공공 OpenAPI(ITS 국가교통정보센터)로 CCTV 주소를 조회하고 YOLO에 연결 |
| `07_groq/` | Groq API 기본 호출과 챗봇 실습 (진행 중) |
| `08_huggingface/` | HuggingFace Inference로 LLM 채팅, 텍스트-이미지 생성 |
| `09_transformers/` | 문장 유사도, 감정 분석, 텍스트 생성, 요약·번역 (`eng/`, `kor/`) |
| `10_ocr/` | pytesseract로 이미지 속 글자 추출, 언어 옵션 |
| `11_streamlit/` | Streamlit으로 CCTV YOLO 탐지 화면과 실시간 개수 그래프 |
| `12_gradio/` | Gradio Interface(인사, 번역, YOLO 탐지)와 Blocks 탭 구성 |
| `13_claude_web/` | Claude로 CCTV 분석 웹 사이트 만들기 (01~05, 스킬과 design.md 적용 단계별) |
| `cls_submit/woori/` | 분류 모델 제출물 (A: 커스텀 모델, B: 표정 분류) |

## 가상환경 (conda)
용도에 따라 환경을 나눠서 씁니다. 작업 전에 어떤 환경을 쓰는지 확인하세요.

| 환경 | Python | 용도 | 주요 패키지 |
|---|---|---|---|
| `py311` | 3.11 | **VS Code 기본 환경**. 일반 실습과 YOLO 예제를 CPU로 실행 | ultralytics, torch(CPU), opencv-python, python-dotenv, pyfiglet, termcolor, schedule |
| `yolo-cls` | 3.11 | **GPU 학습용**. 표정 분류 모델 학습 등 오래 걸리는 작업 (CUDA 12.6) | ultralytics, torch(+cu126), opencv-python, python-dotenv |
| `sahi` | 3.11 | SAHI 슬라이싱 추론 예제 (`05_yolo/02_advance/v05a_10~12`). 큰 이미지의 작은 객체 검출. torch는 CPU 버전 | sahi, ultralytics, torch(CPU), opencv-python, shapely |
| `llm` | 3.11 | Groq API 실습 (`07_groq/`). YOLO와 OpenCV는 설치되어 있지 않음 | groq, python-dotenv, termcolor |
| `label` | 3.9 | 이미지 라벨링 전용 (YOLO 학습 데이터 만들 때) | labelImg, label-studio |
| `base` | 3.14 | 기본 환경. 실습에는 쓰지 않음 | jupyter, pandas |

- 환경 전환: `conda activate py311` (또는 `yolo-cls`, `sahi`, `llm`, `label`)
- VS Code: `Ctrl+Shift+P` → `Python: Select Interpreter` 에서 같은 환경을 고르면 import 경고가 사라집니다.
- GPU가 필요한 학습은 `yolo-cls`에서 실행하세요. `py311`의 torch는 CPU 버전이라 GPU를 쓰지 못합니다.

### 새 PC에서 환경 만들기
```
conda create -n py311 python=3.11 -y
conda activate py311
pip install -r requirements.txt
```
GPU 학습 환경(`yolo-cls`)은 CUDA 버전에 맞는 torch를 설치합니다.
```
conda create -n yolo-cls python=3.11 -y
conda activate yolo-cls
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
pip install ultralytics opencv-python python-dotenv
```
(GPU용 torch를 먼저 설치해야 ultralytics가 CPU용 torch로 덮어쓰지 않습니다.)

SAHI 예제용 환경(`sahi`)은 다음과 같습니다.
```
conda create -n sahi python=3.11 -y
conda activate sahi
pip install ultralytics sahi opencv-python
```

Groq API 실습용 환경(`llm`)은 다음과 같습니다.
```
conda create -n llm python=3.11 -y
conda activate llm
pip install groq python-dotenv termcolor
```

### 환경변수(`.env`)
스트림 주소와 메일 계정처럼 공개하면 안 되는 값은 코드에 쓰지 않고 `.env`에 둡니다.
`.env.example`을 복사해 `.env`를 만들고 값을 채우세요. `.env`는 git에 올라가지 않습니다.

| 변수 | 용도 |
|---|---|
| `STREAM_URL` | 실시간 영상(m3u8 등) 주소. 스트림을 쓰는 예제에서 사용 |
| `GMAIL_ADDRESS` | 알람 메일 발신 주소 (`v05a_03_alaram.py`) |
| `GMAIL_APP_PASSWORD` | 구글 **앱 비밀번호** (계정 비밀번호가 아님) |
| `ALARM_TO_EMAIL` | 알람 메일 수신 주소 |
| `ITS_KEY` | ITS 국가교통정보센터 OpenAPI 인증키 (`06_openapi/`) |
| `GROQ_API_KEY` | Groq API 키 (`07_groq/`) |
| `HF_TOKEN` | HuggingFace 액세스 토큰, Read 권한 (`08_huggingface/`) |

## 저장소에 포함되지 않은 파일
- `yolo11*.pt`: 사전학습 가중치. ultralytics가 처음 실행할 때 자동으로 내려받습니다.
- `yolov11n-face.pt`: 얼굴 검출 모델. 직접 구해서 최상위 폴더에 두세요.
- 영상(`*.mp4`, `*.avi`)과 `runs/`(학습·추론 결과): 예제의 영상 경로는 본인 영상으로 바꿔 쓰세요.
- `images/`, `images.zip`, `weights/`: `05_yolo/02_advance/v05a_16_search.py`를 처음 실행하면 자동으로 받아지는 샘플 이미지와 CLIP 가중치입니다.
- 표정 분류 데이터셋: 얼굴 사진이 들어 있어 올리지 않았습니다. 아래 출처에서 내려받아 사용하세요.

## 데이터 출처와 라이선스
| 데이터 | 라이선스 | 출처 |
|---|---|---|
| Facial Emotion Recognition (FER2013 기반, Roboflow 가공본) | CC BY 4.0 | https://universe.roboflow.com/scene-text/facial-emotion-recognition-c52pq |
| FANE Facial Expressions & Emotion Dataset | CC0 | Kaggle |
| Fashion-MNIST | MIT (Zalando Research) | https://github.com/zalandoresearch/fashion-mnist |
| 예제용 사진 (대부분) | Pexels 라이선스 (무료 사용) | https://www.pexels.com |

- 모델과 예제는 [ultralytics](https://github.com/ultralytics/ultralytics)(AGPL-3.0)를 사용합니다.
- 학습한 모델(`cls_submit/woori/*/best.pt`)은 위 데이터로 만든 결과물입니다.
- 이 저장소의 코드에는 아직 별도 라이선스를 지정하지 않았습니다.
