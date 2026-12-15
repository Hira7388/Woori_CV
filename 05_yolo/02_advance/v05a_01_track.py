import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

from ultralytics import YOLO
import cv2

# 1. 영상 경로 설정QQQQ
cap = cv2.VideoCapture(STREAM_URL)

# 2. 모델 로드
model = YOLO("yolo11n.pt")

# 2-1. 윈도우 화면 크기 조절
cv2.namedWindow("YOLO_TRACK", cv2.WINDOW_NORMAL)

# 3. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    
    # 기존
    # model(frame)
    
    # track
    results = model.track(frame, persist=True)
    
    # 결과 시각화
    annotated_frame = results[0].plot()
    
    # 윈도우 창 생성
    cv2.imshow("YOLO_TRACK", annotated_frame)
    
    # q키를 눌러서 종료 # 뭐 잘 안될때가 있는데 잘 모르겠습니다.
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()

