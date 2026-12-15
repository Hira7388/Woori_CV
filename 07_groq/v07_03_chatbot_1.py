from groq import Groq
import os
from dotenv import load_dotenv

# 1. .env 가져오기
load_dotenv()

# 2. 키 가져오기
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 3. 대화 기록 쌓기
messages = []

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
        messages=messages
    )
    
    answer = res.choices[0].message.content
    print(f"AI 답변 : {answer}")
    messages.append({"role": "assistant", "content": answer})