# 기본 구조 - ValueError
user_input = input("미터값을 입력해주세요 : ")
# print(user_input)
# 미터값을 입력해주세요 : 132456
# 132456

try:
    # meter 값을 feet 값으로 변환 (3.28084)
    meter = float(user_input)
    feet = meter * 3.28084
    print(f"{meter}m는 {feet:.2f}ft입니다.")
except ValueError:
    print("값이 올바르지 않습니다. 숫자를 입력해주세요!")
    
# 미터값을 입력해주세요 : 951
# 951.0m는 3120.08ft입니다.
# 미터값을 입력해주세요 : ㄹ이
# 값이 올바르지 않습니다. 숫자를 입력해주세요!