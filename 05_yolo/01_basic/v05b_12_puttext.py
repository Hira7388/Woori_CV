import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

import cv2
from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")
# 2. stream url 설정
stream_url = STREAM_URL
cap = cv2.VideoCapture(stream_url)

# 3. 실시간 프레임 처리

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Stream URL을 가져오지 못했습니다.")
        break    
    
    # 3-1. YOLO 추론
    results = model(frame)
    
    # 3-2. 탐지 결과
    annotated_frame = results[0].plot() # 탐지 박스가 그려진 프레임
    
    # 3-3. 표시할 값
    count = len(results[0].boxes) # 탐지 모델이기에 바운드 박스로 접근한다. 바운드 박스의 갯수를 저장
    # status = "Safe"
    # color = (255, 0, 0) # Red, Green, Blue 순이 아닌가? 파란색이라고 함
    # 여기에 탐지되는 객체 수에 따라서 status, color 변경되도록 코드 작성해주세요.
    # status = ["Safe", "Danger"]
    # color = [(255, 0, 0), (0, 0, 255)]
    
    # if count > 10:
    #     status = status[1]
    #     color = color[1]
    # else:
    #     status = status[0]
    #     color = color[0]

    # [더 깔끔하고 유지보수 좋은 방법]
    # 현재 코드의 아쉬운 점
    #   1) status, color 리스트를 같은 이름의 문자열/튜플로 덮어씀 (status = status[1]).
    #      매 프레임 리스트를 다시 만들기 때문에 동작은 하지만, 한 변수가 리스트 -> 문자열로
    #      타입이 바뀌어 읽기 어렵고, 루프 밖으로 옮기는 순간 버그가 납니다.
    #   2) 기준값 10, 색상값이 코드 중간에 박혀 있음 (매직 넘버). 바꿀 때 찾아다녀야 합니다.
    #   3) 인덱스([0], [1])로 접근하면 어떤 값이 Safe인지 한눈에 안 보이고, 단계가 늘면 if-else가 길어집니다.
    #
    # 개선 방법 1: 파일 상단에 상수로 분리 + 함수로 판단 로직 캡슐화
    #
    #   # --- 파일 상단 ---
    #   DANGER_THRESHOLD = 10          # 이 값을 넘으면 Danger
    #   BLUE = (255, 0, 0)             # OpenCV는 RGB가 아니라 BGR 순서
    #   RED = (0, 0, 255)
    #
    #   def get_status(count):
    #       """탐지 객체 수에 따라 (상태 문자열, 색상)을 반환"""
    #       if count > DANGER_THRESHOLD:
    #           return "Danger", RED
    #       return "Safe", BLUE
    #
    #   # --- 루프 안 ---
    #   count = len(results[0].boxes)
    #   status, color = get_status(count)
    #
    # 개선 방법 2: 단계가 3개 이상으로 늘어날 때는 (기준, 상태, 색상) 표로 관리
    #
    LEVELS = [                     # 큰 기준부터 검사
        (10, "Danger",  (0, 0, 255)),
        (5, "Warning", (0, 255, 255)),
        (0,  "Safe",    (255, 0, 0)),
    ]
    def get_status(count):
        for threshold, status, color in LEVELS:
            if count >= threshold:
                return status, color
    #
    #   -> 단계 추가/수정은 LEVELS 표만 고치면 되고, 로직 코드는 건드리지 않습니다.
    status, color = get_status(count)

    # 3-4. 탐지 객체 수 및 상태 표시
    cv2.putText(
        annotated_frame,                    # 글자를 그릴 영상
        f"Detected : {count}, {status}",    # 출력할 문자열
        (10, 30,),                          # 글자 좌측 시작 좌표
        cv2.FONT_HERSHEY_SIMPLEX,           # 폰트 스타일 (이게 가장 보편적으로 사용되는 폰트)
        1,                                  # 폰트 크기
        color,                              # 글자 색상
        2,                                  # 글자 두께
    )
    
    # 3-5. 윈도우 창 출력
    cv2.imshow("CCTV YOLO PUTTEXT", annotated_frame)
    
    # 3-6. q키를 눌러 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러 종료합니다.")
        break
    
# 4. 자원 해제
cap.release()
cv2.destroyAllWindows()