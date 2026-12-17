import gradio as gr
from deep_translator import MyMemoryTranslator

# 1. 번역 함수 정의
def trans_en_to_ko(sentence):
    translated_sen = MyMemoryTranslator(source="en-US", target="ko-KR").translate(sentence)
    return translated_sen

# 2. Gradio 웹 인터페이스 생성 + 실행
gr.Interface(
    fn=trans_en_to_ko,
    inputs="text",
    outputs="text",
    title="간단한 번역 웹 사이트",
    description="영어 문장을 입력하면 한국어로 번역됩니다."
).launch()