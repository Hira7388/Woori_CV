# is_raining = True # 비가 오는가?
# 아. 맞다 우산
# is_raining = False # 비가 오는가?
# 우산을 안 챙겨도 됩니다.
# 
# if is_raining:
    # print("아. 맞다 우산")
# else:
    # print("우산을 안 챙겨도 됩니다.")
    
temp = 28 # 오늘 온도
# 괜찮다. 반팔 입자

if temp >= 30:
    print("덥다 더워~ 나시 입자")
elif temp >= 20:
    print("괜찮다. 반팔 입자")
elif temp >= 10:
    print("쌀쌀해, 긴팔 챙기자")
else:
    print("너무 추워 코트를 입자")