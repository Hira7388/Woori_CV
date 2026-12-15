import os
import cv2
from datetime import datetime
import schedule
import time

# 사진 캡쳐 간격 설정 (5 "초는 하단에 seconds 확인")
interval_time = 5

# 1. 경로 지정 및 폴더 만들기
save_dir = "04_data\captured_images"
os.makedirs(save_dir, exist_ok=True)

def capture_images():
    # 2. 카메라 켜기
    camera = cv2.VideoCapture(0)
    # 3. 사진 찍기 및 저장
    success, frame = camera.read()
    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(save_dir, f"{timestamp}.jpg")
        
        cv2.imwrite(filepath, frame)
        print(f"사진 저장이 완료되었습니다. 경로 : {filepath}")
    else:
        print("카메라를 불러오지 못했습니다.")
    # 4. 카메라 끄기
    camera.release()
    print("성공적으로 이미지 수집 완료")

# 스케쥴러 설정
schedule.every(interval_time).seconds.do(capture_images)
print(f"{interval_time}초 간격으로 데이터를 수집합니다.")

# 스케쥴러 실행
while True:
    schedule.run_pending()  # 설정된 작업을 실행
    time.sleep(1)   # 1초 대기
    
# 실제로 실무에서 이미지 수집을 한다고 하면 하루에 들어오는 데이터 수집이 엄청 많다.
# 야외 사진인대 저녁에 해가 떨어지고 난 후 사진은 필요가 없다. -> 이 시간대의 자료 수집은 멈춘다.
# 이렇게 특정 시간에 데이터를 수집하도록 할 수 있다.