import streamlit as st
from ultralytics import YOLO
import cv2
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

# 1. st 페이지 기본 설정
st.set_page_config(layout="wide")
st.title("YOLO 실시간 CCTV 탐지")

# 2. 영상 출력용 공간 설정
frame_placeholder = st.empty()

# 3. 비디오 경로 설정
cap = cv2.VideoCapture(os.getenv("STREAM_URL"))

# 4. 모델 로드
# 실행 위치와 상관없이 상위 폴더(woori)의 가중치를 사용
model = YOLO(Path(__file__).resolve().parent.parent / "yolo11n.pt")

# 5. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 호출 실패")
        break
    
    # 5-1. 모델 추론
    results = model(frame)
    
    # 5-2. 탐지 결과 이미지
    annotated_frame = results[0].plot()
    
    # 5-3. frame placeholder에 프레임 갱신
    frame_placeholder.image(annotated_frame, channels="BGR")
    
# 6. 자원 해제
cap.release()
# cv2.destroyAllWindows()   # 윈도우창 생성 대신에 frame_placeholder를 사용하기 때문에 사용하지 않음
    