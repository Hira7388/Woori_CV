# 상황 : 고객사마다 다른 데이터 수집 일정에 맞추어 스케쥴링 해보세요
import os
import cv2
from datetime import datetime
import schedule
import time

# 사진 캡쳐 간격 설정 (5 "초는 하단에 seconds 확인")
interval_time = 5

def capture_images():
    # 1. 경로 지정 및 폴더 만들기
    save_dir = "04_data\captured_images"
    os.makedirs(save_dir, exist_ok=True)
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
    
def schedule_business(company_name:str):
    schedule.every(interval_time).seconds.do(capture_images).tag(company_name)
    
    
c_name = input("고객사명을 입력하세요")

schedule_business(c_name)

while True:
    schedule.run_pending()
    time.sleep(1)