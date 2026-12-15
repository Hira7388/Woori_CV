import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

import cv2
from ultralytics import solutions

# 1. 비디오 경로 설정
cap = cv2.VideoCapture(STREAM_URL)

# 2. 구역 좌표
region_points = {
    "region-01" : [(228, 246), (236, 415), (377, 386), (307, 256)],
    "region-02" : [(316, 262), (405, 409), (499, 386), (378, 261)],
    "region-03" : [(515, 387), (636, 424), (637, 345), (605, 318), (553, 336)],
}

# 3. 모델 로드
yolo_region = solutions.RegionCounter(
    model="yolo11n.pt",
    region=region_points,
    line_width=1, 
)
# 4. 프레임 처리

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    
    # 4-1. 프레임 크기 조정
    re_frame = cv2.resize(frame, (640, 480))   # 들어오는 영상 사이즈를 재조정
    
    # 4-2. 모델 추론(구역 내 객체 수 계산)
    results = yolo_region(re_frame)
    
    # 4-2. 윈도우 창 생성
    cv2.imshow("Region", results.plot_im)
    
    # 4-4. q키를 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q 키를 눌러서 종료!")
        break
    
# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()

# - 실습 : 영역 설정 + 2, 그 중 하나는 다각형 + 1