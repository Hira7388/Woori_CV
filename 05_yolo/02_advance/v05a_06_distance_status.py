# 거리 기반 상태 분류
    # 입력 영상은 자유롭게
    # 픽셀 거리는 자유롭게 설정
    # 기본 상태는 Danger, Warning, Safe + @
    # 영상이 아닌 터미널에 출력이 되도록 해주세요.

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
    
    # 내 버전
    # # 4-1. 객체 거리 계산
    # results = distance.process(frame)
    
    # # 4-2. 두 객체 픽셀 거리
    # distance_object = results.pixels_distance
    
    # # 4-3. 윈도우 창 생성
    # cv2.imshow("Distance", results.plot_im)

    # # 4-4. q키로 눌러서 종료
    # if cv2.waitKey(1) == ord('q'):
    #     print("q 키를 눌러서 종료!!")
    #     break
    
    # if distance_object == None or distance_object == 0: # 거리가 0이 아니거나 2개를 고르지 않았다면
    #     continue;
    
    # if distance_object > 300:
    #     print(f"거리: {distance_object}, 상태: Safe")
    # elif distance_object > 150:
    #     print(f"거리: {distance_object}, 상태: Warning")
    # else:
    #     print(f"거리: {distance_object}, 상태: Danger")
    
    # 강사님 버전
    results = distance(frame)
    
    annotated_frame = results.plot_im
    
    pixel_distance = results.pixels_distance
    
    cv2.imshow("Distance", annotated_frame)
    
    # 4-4. q키로 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
            print("q 키를 눌러서 종료!!")
            break
    
    if pixel_distance is None or  pixel_distance == 0:
        print("[거리] ----px 없음")
        continue
    
    if pixel_distance >= 150:
        status = "Safe"
    elif pixel_distance >= 100:
        status = "Warning"
    else:
        status = "Danger"
    
    print(f"거리: {pixel_distance}, 상태: {status}")

# 5. 자원 해제
cap.release()
cv2.destroyAllWindows()

# 좌클릭으로 두 사람을 클릭하면 선이 이어지면서 거리가 나온다, 우클릭하면 해제 (cm는 아니고 픽셀 단위다)