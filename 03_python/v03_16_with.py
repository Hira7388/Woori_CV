# 1. 파일 쓰기 - "w" 모드 (이미 있으면 덮어씀)
# with open("memo.txt", "w", encoding="utf-8") as f:
#     f.write("안녕하세요. 저는 Wang 입니다.\n")
#     f.write("with문이 자동으로 닫아줍니다.\n")

# 2. 파일 읽기 - "r" ahem
# with open("memo.txt", "r", encoding="utf-8") as  f:
    # text = f.read()

# print(text)
# 안녕하세요. 저는 Wang 입니다.
# with문이 자동으로 닫아줍니다.
#

# 3. 이어 쓰기 - "a" 모드
with open("memo.txt", "a", encoding="utf-8") as f:
    f.write("새로운 한 줄을 추가하겠습니다.\n")
# 안녕하세요. 저는 Wang 입니다.
# with문이 자동으로 닫아줍니다.
# 새로운 한 줄을 추가하겠습니다.
# 
