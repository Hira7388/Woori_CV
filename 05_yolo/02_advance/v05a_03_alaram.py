import os
from dotenv import load_dotenv

load_dotenv()
STREAM_URL = os.getenv("STREAM_URL")  # .env 에 설정 (README 참고)

from ultralytics import solutions
import cv2

# 1. 비디오 경로 설정
cap = cv2.VideoCapture(STREAM_URL)

# 2. 이메일 정보 설정
from_email = os.getenv("GMAIL_ADDRESS")
password = os.getenv("GMAIL_APP_PASSWORD")
to_email = os.getenv("ALARM_TO_EMAIL")

# 3. 모델 로드
google_alarm = solutions.SecurityAlarm(
    model = "yolo11n.pt",
    classes = [2], # 2는 차량
    records = 2, # 몇 명 이상일 때 알릴지
)

# 4. SMTP 서버 인증
google_alarm.authenticate(from_email, password, to_email)

# 5. 비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print()
        break
    
    # 성공했을 때
    results = google_alarm(frame)
    
    # 윈도우 창 생성
    cv2.imshow("ALARM", results.plot_im)
    
    # q 키를 눌러서 종료
    if cv2.waitKey(1) == ord('q'):
        print("q 키를 눌러서 종료합니다")
        break
    
# 6. 자원 해제
cap.release()
cv2.destroyAllWindows()

# - 이메일 알람으로 오는 문구를 변경해주세요.