import os   # 폴더를 만들기 위해
import cv2  # 카메라를 다루는 도구
from datetime import datetime   # 지금 시간을 알려주는 도구

# 1. 사진을 저장할 폴더 준비
save_dir = "04_data/captured_images"
os.makedirs(save_dir, exist_ok=True) # exist_ok=True는 폴더가 없으면 자동으로 만든다.

# 2. 카메라 On
cap = cv2.VideoCapture(0) # 컴퓨터에 연결된 카메라의 인덱스 번호로 가져온다.

# 3. 사진 한장 찍기
success, frame = cap.read() # 성공여부와 1프레임 사진 한 장을 가져온다.
if success:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") # 오늘의 연월일시분초 다 가져온다.
    file_path = os.path.join(save_dir, f"{timestamp}.jpg") # 찍은 사진을 save_dir 경로에, 오늘 {연월일시분초}.jpg로 생성
    
    # 파일로 저장
    cv2.imwrite(file_path, frame) # file_path 경로에 frame 찍은 사진 생성
    print(f"사진이 저장됐습니다. => 경로 : {file_path}")
else:
    print("카메라를 찾을 수 없습니다.")

# 4. 카메라 Off
cap.release() # 카메라 끄기
