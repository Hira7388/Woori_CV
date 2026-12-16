from transformers import pipeline

# 1. 텍스트 생성 파이프라인 생성
generator = pipeline("text-generation", model="skt/kogpt2-base-v2")

# 2. 시드 문장 입력
q = input("생성될 문장을 입력해주세요 : ")
# 오늘 전국적으로 화창한 날씨가 이어지겠습니다. 서울 날씨는

# 3. 텍스트 생성 실험
results = generator(
    q, 
    max_new_tokens=50,
    num_return_sequences=1, # 반환 문장 개수
    truncation=True,        # 입력이 모델 최대 길이 초과하면 자동
)

# 4. 결과 출력
print(results[0]["generated_text"])
# 오늘 전국적으로 화창한 날씨가 이어지겠습니다. 서울 날씨는 종일 선선하겠는데요.
# 다만 아침에는 서해안과 내륙을 중심으로 안개 끼는 곳이 있겠고요.
# 낮 동안에는 활동하기에 무난하겠습니다.
# 오늘은 전국이 대체로 맑은 날씨를 보이겠고요.
# 또 밤사이에도 안개가 짙게