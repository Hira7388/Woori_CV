# Woori_CV

Python 기초, 데이터 수집, YOLO(ultralytics)를 배우며 만든 실습 코드 모음입니다.

## 구성
| 폴더 | 내용 |
|---|---|
| `03_python/` | Python 기초 (변수, 반복문, 함수, 클래스, 라이브러리 등) |
| `04_data/` | OpenCV 캡처, 이미지 증강, 스케줄 실습 |
| `05_yolo/01_basic/` | YOLO 분류·검출·포즈·세그멘테이션, 스트림 처리, 표정 분류 모델 학습 |
| `05_yolo/02_advance/` | 객체 추적, 히트맵, 알람, 블러, 거리 계산 |
| `cls_submit/woori/` | 분류 모델 제출물 (A: 커스텀 모델, B: 표정 분류) |

## 실행 준비
```
conda create -n woori python=3.11 -y
conda activate woori
pip install -r requirements.txt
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

## 저장소에 포함되지 않은 파일
- `yolo11*.pt`: 사전학습 가중치. ultralytics가 처음 실행할 때 자동으로 내려받습니다.
- `yolov11n-face.pt`: 얼굴 검출 모델. 직접 구해서 최상위 폴더에 두세요.
- 영상(`*.mp4`, `*.avi`)과 `runs/`(학습·추론 결과): 예제의 영상 경로는 본인 영상으로 바꿔 쓰세요.
- 표정 분류 데이터셋: 얼굴 사진이 들어 있어 올리지 않았습니다. 아래 출처에서 내려받아 사용하세요.

## 데이터 출처와 라이선스
| 데이터 | 라이선스 | 출처 |
|---|---|---|
| Facial Emotion Recognition (FER2013 기반, Roboflow 가공본) | CC BY 4.0 | https://universe.roboflow.com/scene-text/facial-emotion-recognition-c52pq |
| FANE Facial Expressions & Emotion Dataset | CC0 | Kaggle |
| Fashion-MNIST | MIT (Zalando Research) | https://github.com/zalandoresearch/fashion-mnist |

- 모델과 예제는 [ultralytics](https://github.com/ultralytics/ultralytics)(AGPL-3.0)를 사용합니다.
- 학습한 모델(`cls_submit/woori/*/best.pt`)은 위 데이터로 만든 결과물입니다.
- 이 저장소의 코드에는 아직 별도 라이선스를 지정하지 않았습니다.
