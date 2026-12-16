from transformers import pipeline

# 1. 감정 분석 파이프라인 생성
classifier = pipeline("sentiment-analysis", model="tabularisai/multilingual-sentiment-analysis")

# 2. 분석할 문장 입력
# text = "I'm feeling really great today"
# 감정 분석 결과 : POSITIVE
# 감정 분석 점수 : 0.9999

text = """난 여기서 최선을 다 한 걸까
아니면 내년에도 여기에 있게 될까
아니면 나의 좋은 시절은 아직 안 온 거야?
"""

# 3. 감정 추론
results = classifier(text)

# 4. 결과 확인
print(f"감정 분석 결과 : {results[0]['label']}") # 긍정, 부정
print(f"감정 분석 점수 : {results[0]['score']:.4f}") # 라벨링 점수

