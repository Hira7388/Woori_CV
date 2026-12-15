import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

import cv2

# 1. 비디오 경로 설정
cap = cv2.VideoCapture(STREAM_URL)

points = [] # 좌표값 담을 상자

# 2. 마우스 이벤트 처리 함수
def moust_callback(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        print(f"{x, y}")

# 3. 윈도우 창 설정 및 콜백 함수 등록
cv2.namedWindow("GetXY", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("GetXY", moust_callback)

# 4. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임을 불러오지 못했습니다.")
        break
    
    # 4-1. 프레임 크기 조정
    re_frame = cv2.resize(frame, (640, 480))
    
    # 4-2. 윈도우 창 생성
    cv2.imshow("GetXY", re_frame)
    
    # 4-2. q 키를 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q키를 눌러서 종료")
        break
    
# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()

# 6. 좌표 사용 안내
# 좌상단 1번, 우상단 4번
# 좌하단 2번, 우하단 3번