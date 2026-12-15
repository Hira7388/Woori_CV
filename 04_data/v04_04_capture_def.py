import os
import cv2
from datetime import datetime

# 03번 코드를 함수로 만들어주세요.
def capture_images():
    # 코드 작성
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
    
# 1. 경로 지정 및 폴더 만들기
save_dir = "04_data\captured_images"
os.makedirs(save_dir, exist_ok=True)

capture_images()