# 이 코드는 sahi 가상 환경을 사용한다.
from sahi.predict import get_prediction
from sahi import AutoDetectionModel

# 1. 모델 경로
model_path = "yolo11n.pt"

# 2. 모델 로드
detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path,
    confidence_threshold=0.4,
)

# 3. 기본 추론
results = get_prediction(
    "demo_data/small-vehicles1.jpeg",
    detection_model,
)

# 4. 결과 저장
results.export_visuals(export_dir="sahi/", file_name="results_org")

# 5. 탐지 개수 출력
print(f"탐지 수 : {len(results.object_prediction_list)}")
print("기본 추론 완료")