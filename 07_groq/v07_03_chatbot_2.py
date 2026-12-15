## v07_03_chatbot_1에서 빼먹은게 있어서 추가로 진행
from groq import Groq
import os
from dotenv import load_dotenv

# 1. .env 가져오기
load_dotenv()

# 2. 키 가져오기
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 3. 대화 기록 쌓기 + AI 성격 규칙 지정
messages = [{"role": "system", "content": "너는 아주 친절한 AI 전문가야 대답은 짧게 답하고 항상 한국말로 답해줘"}]

# 4. 대화 진행
while True:
    q = input("나 : ")
    if q == "exit":
        print("exit를 입력해서 종료합니다.")
        break
    
    # 4-1. 내 질문을 기록에 추가
    messages.append({"role": "user", "content": q})
    res = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.7 # 높을수록 다양한 답 
    )
    
    answer = res.choices[0].message.content
    print(f"AI 답변 : {answer}")
    messages.append({"role": "assistant", "content": answer})