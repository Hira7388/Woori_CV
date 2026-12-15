import cv2
from ultralytics import YOLO
from v06_03_openapi_def import its_cctv

# 1. 비디오 경로 설정
test_url = its_cctv(100)
cap = cv2.VideoCapture(test_url)

# 2. 모델 로드
model = YOLO("yolo11n.pt")

# 3. 프레임 처리
cv2.namedWindow("ITS_YOLO", cv2.WINDOW_NORMAL)
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    
    # 3-1. 모델 추론
    results = model(frame)
    
    # 3-2. 결과 프레임을 창에 표시
    cv2.imshow("ITS_YOLO", results[0].plot())
    
    # 3-3. q키를 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q키를 눌러서 종료")
        break
    
# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()