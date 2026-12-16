from transformers import pipeline

# 1. 감정 분석 파이프라인 생성
classifier = pipeline("sentiment-analysis")

# 2. 분석할 문장 입력
# text = "I'm feeling really great today"
# 감정 분석 결과 : POSITIVE
# 감정 분석 점수 : 0.9999

text = "Have I done my best here, or will I be here next year, or Are these my best years Yet? Was looking forward to Being important but I'm not important yet"
text2 = "If you put this scene, On a movie screen, Is it called a happy end?, If the world gets me, Where I'm supposed to be, Well I know I've made it then? It so hard"
# 3. 감정 추론
results = classifier(text+text2)

# 4. 결과 확인
print(f"감정 분석 결과 : {results[0]['label']}") # 긍정, 부정
print(f"감정 분석 점수 : {results[0]['score']:.4f}") # 라벨링 점수

