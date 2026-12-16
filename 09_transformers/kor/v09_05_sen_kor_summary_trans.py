from transformers import pipeline
from deep_translator import MyMemoryTranslator

def trans_en_to_ko(sentence):
    translated_sen = MyMemoryTranslator(source="en-US", target="ko-KR").translate(sentence)
    return translated_sen
    
# 1. 요약 파이프라인 생성
summarizer = pipeline("summarization", model="eenzeenee/t5-base-korean-summarization")

# 2. 요약할 원문
text ="""열심히 하겠습니다. 그래서 게임적인 부분, 게임 외적인 부분 모두 다 결국에는 메이플스토리가 더 많은 분들과 함께 더 오랜 시간 하기 위한 그런 변화라는 저의 마음을 좀 알아 주셨으면 좋겠고요. 감사합니다. 여러분들 덕분에... 네, 여러 가지 우여곡절 끝에 그래도 이곳에서 이렇게 즐거운 쇼케이스 할 수 있었던 것 같고요. 저희는 지금까지 늘 그랬듯이 여러분들에게 더 좋은 기억과 더 좋은 위로를 드리기 위해서 최선을 다하겠습니다. 저도 당연히 그리고 그 여정에 함께할 거고요. 몇몇 분들이 저 어디 가는 줄 알고 약간 그... 걱정해 주시는 걸 봤는데, 어디 안 갑니다. 어디 안 가고, 여러분들과 함께합니다. 그래서... 요즘 많이 힘들거든요? 근데 많이 힘들어도 사실 여기 계신 분들이 이렇게 좋은 모습 보여주시면 제가 더욱 더 오랜 시간 여러분들과 함께, 즐겁게 할 수 있을 것 같습니다. 감사합니다."""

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