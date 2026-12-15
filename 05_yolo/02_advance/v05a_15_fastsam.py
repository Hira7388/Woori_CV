import cv2
from ultralytics import FastSAM

# 1. 입력 이미지 경로 지정
img_path = "05_yolo/02_advance/fastsam.jpg"

# 2. FastSAM 모델 로드
model = FastSAM("FastSAM-s.pt")

# 3. 텍스트 프롬프트 입력 # 원래는 사전 학습된 모델에서 학습된 객체만 찾지만 이건 내가 texts로 설정한 객체를 찾는다.
results = model(img_path, texts="white color dog")

# 4. 결과 이미지
output_path = "fastsam_result.jpg"
output_image = results[0].plot()

# 5. 결과 저장
cv2.imwrite(output_path, output_image)
print(f"결과 이미지가 저장 돼었습니다. {output_path}")