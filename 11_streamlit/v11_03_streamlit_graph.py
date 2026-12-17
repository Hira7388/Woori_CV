from pathlib import Path
import streamlit as st
from ultralytics import YOLO
import cv2
import os
import pandas as pd
from dotenv import load_dotenv
load_dotenv()

# 1. 화면 구성
frame_box = st.empty()
chart_box = st.empty()

# 2. 모델 로드
@st.cache_resource # 캐시에 저장되어서 다시 불러올 필요 없음
def load_model():
    return YOLO(Path(__file__).resolve().parent.parent / "yolo11n.pt")

model = load_model()

# 3. CCTV 연결
cap = cv2.VideoCapture(os.getenv("STREAM_URL"))

# 4. 프레임 처리
while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        print("프레임 호출 실패")
        st.warning("프레임 호출 실패")
        break
    
    # 4-1. 모델 추론
    results = model(frame)[0] # [0]을 하면 한 장씩 가져온다?
    
    # 4-2. 클래스 이름 추출
    labels = [model.names[int(c)] for c in results.boxes.cls]
    
    # 4-3. 영상 갱신
    frame_box.image(results.plot(), channels="BGR")
    
    # 4-4. 아래 그래프 갱신
    # print(labels)
    labels_series = pd.Series(labels, dtype=str)
    # print(lables_series)
    counts = labels_series.value_counts()
    chart_box.bar_chart(counts)
    
# 5. 자원 해제
cap.release() 
cv2.destroyAllWindows()