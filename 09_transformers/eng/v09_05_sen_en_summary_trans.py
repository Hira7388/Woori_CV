from transformers import pipeline
from deep_translator import MyMemoryTranslator

def trans_en_to_ko(sentence):
    translated_sen = MyMemoryTranslator(source="en-US", target="ko-KR").translate(sentence)
    return translated_sen
    
# 1. 요약 파이프라인 생성
summarizer = pipeline("summarization", model="t5-small")

# 2. 요약할 원문
text ="""Have I done my best here, or
Will I be here next year, or
Are these my best years yet?
Was looking forward to
Being important but
I'm not important yet
If you put this scene on a movie screen
Is it called a happy end?
If the world gets me
Where I'm supposed to be
Will I know I've made it then?
It's so hard
Can we skip to the good part?

If there's a good part then
I hope it's not far 'cause
I thought it'd be today
I napped on campus and
I smoked at dances but
It didn't feel so great
If you put this scene on a movie screen
Is it called a happy end?
If the world gets me
Where I'm supposed to be
Will I know I've made it then?
It's so hard"""

# 3. 요약 실행
summary = summarizer(
    text,
    min_length=50,   # 최소 토큰 수 → 너무 짧은 요약 방지
    max_length=70,   # 최대 토큰 수 → 길이 폭주 방지
    do_sample=False  # 결정적(greedy) 생성 → 매번 동일 결과
)

# 4. 결과 텍스트 추출 → 출력
sum_text = summary[0]['summary_text']  # 첫 결과의 'summary_text' 키 → 요약 문자열
print(f"요약된 문장 : {sum_text}")

kr_sum_text = trans_en_to_ko(sum_text)
print(f"번역된 문장 : {kr_sum_text}")