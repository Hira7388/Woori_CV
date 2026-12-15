import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

# 영상 cctv 받아서 어떻게 탐지하는지 학습
# from ultralytics import YOLO

# # 1. 모델 로드
# model = YOLO("yolo11n.pt")

# # 모델 클래스 네임 확인하는 방법
# # print(model.names)

# # 2. 모델 추론
# model(
#     "05_yolo/01_basic/city.mp4",
#     save=True,
#     # classes=[0, 2],  # COCO 클래스 ID: 0=person, 2=car, 5=bus
#     # iou=0.7,   # 겹침 비율에 따라서 결과 이미지에 표시할지 말지 설정
# )

import cv2

# 1. CCTV 스트림 주소
stream_url = STREAM_URL
cap = cv2.VideoCapture(stream_url)

# 2. 실시간 프레임 처리
while cap.isOpened():# 영상은 이미지가 계속 출력되는 것이기 때문에 # 스트림 주소를 열어주고
    success, frame = cap.read() # 영상을 읽어오는데 성공했는지(bool), 프레임을 가져온다.
    if not success:
        print("CCTV URL 확인해주세요.")
        break
    
    cv2.imshow("CCTV", frame)
    
    # 2-1. 'q' 키를 눌러서 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

# 3. 자원 해제
cap.release()
cv2.destroyAllWindows()