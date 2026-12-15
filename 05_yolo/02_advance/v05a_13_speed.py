import os
import cv2
from dotenv import load_dotenv
from ultralytics import solutions

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")

# 1. 비디오 경로 설정
cap = cv2.VideoCapture(STREAM_URL)

# 2. 모델 로드
yolo_speed = solutions.SpeedEstimator(
    model="yolo11n.pt",
    classes=[2],
    line_width=1,
    meter_per_pixel=0.5,
    max_speed=120
)

# 3. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 로드 실패")
        break
    
    # 3-1. 모델 추론
    results = yolo_speed(frame)
    
    # 3-2. 윈도우 창 생성
    cv2.imshow("Speed", results.plot_im)

    # 3-3. q키를 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q키를 눌러서 종료")
        break
    
# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()