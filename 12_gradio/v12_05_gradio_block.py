import gradio as gr
from deep_translator import MyMemoryTranslator
from ultralytics import YOLO

# 지금까지 만든 함수 3개 가져오기
model = YOLO("yolo11n.pt")

# 간단한 함수 정의
def say_hello(name):
    return "Hello " + name

# 번역 함수 정의
def trans_en_to_ko(sentence):
    translated_sen = MyMemoryTranslator(source="en-US", target="ko-KR").translate(sentence)
    return translated_sen

# 모델 추론 함수
def det_image(image):
    results = model(image)
    annotated_image = results[0].plot()
    return annotated_image

# 2. 탭 3개로 묶기
with gr.Blocks() as gr_web:
    gr.Markdown("# 내가 만든 웹 모음")
    
    with gr.Tab("인사"):
        name_box = gr.Textbox(label="이름")
        hello_out = gr.Textbox(label="인사말") 
        gr.Button("인사하기").click(say_hello, name_box, hello_out)
        
    with gr.Tab("번역"):
        en_box = gr.Textbox(label="영어")
        ko_box = gr.Textbox(label="한국어")
        gr.Button("번역하기").click(trans_en_to_ko, en_box, ko_box)
        
    with gr.Tab("YOLO 탐지"):
        img_in = gr.Image(type="numpy", label="사진 올리기")
        img_out = gr.Image(label="탐지 결과")
        gr.Button("탐지하기").click(det_image, img_in, img_out)
        
gr_web.launch(share=True)