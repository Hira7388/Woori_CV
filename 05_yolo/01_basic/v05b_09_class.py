from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 모델 클래스 네임 확인하는 방법
# print(model.names)

# 2. 모델 추론
model(
    "05_yolo/01_basic/yolo_09_input.jpg",
    save=True,
    classes=[0, 2],  # COCO 클래스 ID: 0=person, 2=car, 5=bus
    iou=0.7,   # 겹침 비율에 따라서 결과 이미지에 표시할지 말지 설정
)

# - 입력 이미지에서 사람, 자동차, 버스만 탐지됩니다.