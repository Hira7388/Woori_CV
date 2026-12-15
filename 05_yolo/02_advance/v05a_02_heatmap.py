import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

import cv2
from ultralytics import solutions

# 1. 비디오 경로 설정
cap = cv2.VideoCapture(STREAM_URL)

# 2. 모델 로드
heatmap = solutions.Heatmap(
    model="yolo11n.pt",
    colormap=cv2.COLORMAP_CIVIDIS
)

# 3. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("비디오 읽기 실패")
        break
    
    results = heatmap(frame)
    
    annotated_frame = results.plot_im # 원래는 results[0].plot()
    
    # 윈도우 창 생성
    cv2.imshow("HEATMAP", annotated_frame)
    
    # q키 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()