import cv2  #욜로 쓸때 자주 쓰는 친구
from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n-cls.pt")

# print(model.names)

# 2. 모델 추론
results = model("05_yolo/01_basic/cls_input.jpg")

# 3. 결과 시각화
result_image = results[0].plot()

# 4. 
output_path = "./result_image.jpg"
cv2.imwrite(output_path, result_image)
print("결과 저장 완료")