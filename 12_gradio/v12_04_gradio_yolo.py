import gradio as gr
from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 2. 모델 추론 함수
def det_image(image):
    results = model(image)
    annotated_image = results[0].plot()
    return annotated_image

# 3. 웹 인터페이스 생성 + 실행
gr.Interface(
    fn=det_image,
    inputs=gr.Image(type="numpy"),
    outputs=gr.Image(),
    title="YOLO 이미지 객체 탐지",
    description="이미지를 업로드하면 YOLO 모델이 객체를 탐지",
).launch()
