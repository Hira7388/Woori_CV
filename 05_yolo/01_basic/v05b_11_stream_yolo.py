import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

import cv2
from ultralytics import YOLO

# 모델 로드
model = YOLO("yolo11x.pt")
# n => s => m => l => x 순서로 모델 사이즈가 좋아진다. (x로 갈수록 더 큰 모델)
# x로 돌려보니 엄청 느려진다.


# CCTV 스트림 주소
stream_url = STREAM_URL
cap = cv2.VideoCapture(stream_url)

# 실시간 프레임 처리
while cap.isOpened():# 영상은 이미지가 계속 출력되는 것이기 때문에 # 스트림 주소를 열어주고
    success, frame = cap.read() # 영상을 읽어오는데 성공했는지(bool), 프레임을 가져온다.
    if not success:
        print("CCTV URL 확인해주세요.")
        break
    
    # 잘 읽어왔을 때
    # 프레임 YOLO 추론
    results = model(frame, conf=0.3, verbose=False) # 터미널에 로그 추적?이 안 보이도록 하는 부분
    
    # 탐지 결과 프레임
    annotated_frame = results[0].plot()
    
    cv2.imshow("CCTV YOLO", annotated_frame)
    
    # 2-1. 'q' 키를 눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 자원 해제
cap.release()
cv2.destroyAllWindows()