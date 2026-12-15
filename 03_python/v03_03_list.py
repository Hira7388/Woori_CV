# 인덱싱 & 슬라이싱-------
colors = ["red", "green", "blue"]
# ----------------------
# 순서 O
# 수정 가능
# 중복 허용

# print(colors[0])
# red # 0부터 시작이다

# print(colors[-1])
# blue # -1은 리스트의 마지막을 가리킨다

# 값 변경 * 주요 메서드
# colors[-1] = "black"
# print(colors)
# ['red', 'green', 'black'] # blue -> black으로 변경된다.

# colors.append("pink")
# print(colors)
# ['red', 'green', 'blue', 'pink'] # 리스트의 마지막에 추가한다.

# colors.insert(1, "purple")
# print(colors)
# ['red', 'purple', 'green', 'blue'] # 특정 위치에 값을 추가한다.

# colors.remove("green")
# print(colors)
# ['red', 'blue'] # 특정 값을 지운다.

# ---------------------------
numbers = [8, 5, 3, 2, 7]
# ---------------------------
# numbers.sort() # 2 3 5 7 8 즉, 오름차순 정렬
# print(numbers)
# [2, 3, 5, 7, 8]

# numbers.sort(reverse=True) # 내림차순 정렬
# print(numbers)
# [8, 7, 5, 3, 2]

# numbers.reverse() # 말 그대로 순서 뒤집기
# print(numbers)
# [7, 2, 3, 5, 8]

# print(2 in numbers) # 리스트 안에 값이 포함되어 있는지 
# True