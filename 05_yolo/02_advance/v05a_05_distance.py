import cv2
from ultralytics import solutions

# 1. 비디오 경로 설정
cap = cv2.VideoCapture("05_yolo/02_advance/people_distance.mp4")

# 2. 모델 로드
distance = solutions.DistanceCalculation(
    model="yolo11n.pt"
)

# 3. 윈도우 창 설정(크기 조절 및 클릭 등록)
cv2.namedWindow("Distance", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("Distance", distance.mouse_event_for_distance)

# 4. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    
    # 4-1. 모델 추론
    results = distance(frame)
    
    # 4-2. 결과 시각화 정보
    annotated_frame = results.plot_im
    
    # 4-3. 윈도우 창 생성
    cv2.imshow("Distance", annotated_frame)

    # 4-4. q키로 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q 키를 눌러서 종료!!")
        break

# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()

# 좌클릭으로 두 사람을 클릭하면 선이 이어지면서 거리가 나온다, 우클릭하면 해제 (cm는 아니고 픽셀 단위다)