from sahi.predict import get_sliced_prediction
from sahi import AutoDetectionModel

# 1. 모델 경로
model_path = "yolo11n.pt"

# 2. 모델 로드
detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path,
    confidence_threshold=0.4,
)

# 3. 모델 추론
results = get_sliced_prediction(
    "demo_data/small-vehicles1.jpeg",
    detection_model,
    slice_height=200,
    slice_width=200,
    overlap_height_ratio=0.1,
    overlap_width_ratio=0.1,
)

# 4. 결과 저장
results.export_visuals(export_dir="sahi/")

# 5. 탐지 개수 출력
print(f"탐지 수 : {len(results.object_prediction_list)}")
print("실행 완료")


## 11번 코드보다 훨씬 더 많이 객체를 추론했다. 모델은 동일한 것을 사용했는대 어떻게 그런 것일까?
## 참고 문헌: https://docs.ultralytics.com/guides/sahi-tiled-inference#introduction-to-sahi
## 기본적으로 모델 추론할 땐 원본 이미지 전체를 보고 추론,
## 이 방법은 원본 이미지를 가로 세로로 일정 크기로 잘라서 그 상자 안에서 추론,
## 장점으로 더 작은 객체로 더 잘 추론한다.
## 단점은 당연히 시간이 더 걸린다.
## overlap은 왜 설정할까? 200, 200씩 자를때 만약 그 사이에 객체가 껴있다면 그건 원래 놓친다.
## 이때 overlap은 그 만큼 더 겹쳐서 자르는 것인대 0.1은 10퍼센트만큼 상자를 겹쳐서 자르는 것이다.