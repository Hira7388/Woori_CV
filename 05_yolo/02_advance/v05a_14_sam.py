import time
from ultralytics import SAM

# 1. SAM 모델 로드
model = SAM("sam_b.pt") # 가벼운 모델

# 2. 이미지 경로 설정
image_path = "05_yolo/02_advance/sam.jpg"

# 3. 추론 시간 측정
start_time = time.time()

# 4. SAM 모델 추론
model(image_path, save=True)

# 5. 추론 시간 측정 종료
end_time = time.time()

# 6. 추론 시간 출력
model_inf_time = end_time - start_time
print(f"총 추론 시간: {model_inf_time:.2f}")
print("SAM 추론 완료")