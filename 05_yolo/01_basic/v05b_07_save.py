from ultralytics import YOLO

# 1. 모델 로드(미리 학습된)
model = YOLO("yolo11n.pt")

# 2. 모델 추론
#model("탐지할 이미지 경로")
model("05_yolo/01_basic/det_inputjpg.jpg", save=True)