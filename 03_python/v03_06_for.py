mix = [1, "Wang", 3.14, True]

# for item in mix:
#     print(item)
# 1
# Wang
# 3.14
# True

for index, item in enumerate(mix):
    print(f"{index+1}번째 아이템은 {item}입니다.")
# 1번째 아이템은 1입니다.
# 2번째 아이템은 Wang입니다.
# 3번째 아이템은 3.14입니다.
# 4번째 아이템은 True입니다.