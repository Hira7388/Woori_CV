# 1. 라이브러리 불러오기
from sentence_transformers import SentenceTransformer, util

# 2. 사전 학습 모델 로드
model = SentenceTransformer("all-MiniLM-L6-v2") # 유사도 측정에 특화된 모델

# 3. 비교할 두 문장 정의(의미가 완전히 다른 문장 예시)
# sen1 = "The cat is sleeping on the sofa"
# sen2 = "Tomorrow, I have a math exam at school"

# 3-1. 비교할 두 문장 정의 (의미가 유사한 문장 예시)
sen1 = "Have I done my best here"
sen2 = "Will I be here next year"



# 4. 문장 -> 숫자 좌표로 변경 (인코딩)
emb1 = model.encode(sen1, convert_to_tensor=True)
# print(emb1)
emb2 = model.encode(sen2, convert_to_tensor=True)
# print(emb2)

# 5. 두 좌표 유사도 측정 (유사도를 측정할 때 코사인 싸인을 활용)
cos_sim = util.pytorch_cos_sim(emb1, emb2)
# -1 : 완전히 반대
# 0 : 의미 무관
# 1 : 완전히 동일 의미

# 6. 결과 출력
print(f"{cos_sim.item():.4f}")
