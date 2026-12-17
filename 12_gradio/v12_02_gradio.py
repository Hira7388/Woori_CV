# Streamlit 보다 훨씬 적은 코드로 가능
# Streamlit은 터미널에서 run으로 실행해야 하지만 여긴 그냥 F5 누르면 됨
import gradio as gr

# 1. 간단한 함수 정의
def say_hello(name):
    return "Hello " + name

# 2. Gradio 인터페이스 생성
gr_web = gr.Interface(
    fn=say_hello, # 실행할 함수
    inputs="text",  # 텍스트 입력창
    outputs="text", # 텍스트 출력창
)

# 3. 웹 실행
gr_web.launch(share=True)