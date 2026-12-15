# # 클래스 : 객체를 만드는 설계도
# # 생성자 : 객체 생성시 자동 실행
# # 속성 : 객체가 가진 값
# # 메서드 : 클래스 안에서 정의한 함수
# # 객체 : 클래스로 만든 제품

# # 클래스 정의 - (붕어빵 만들기)
# class Bbang:
#     def __init__(self, flavor, price): # 생성자
#         self.flavor = flavor # 속성
#         self.price = price # 속성
        
#     def introduce(self):
#         print(f"이건 {self.flavor} 붕어빵이고, {self.price}원 입니다.")
        
# # 객체 생성 - 클래스로 제품 만들기
# red_been = Bbang("팥", 300)

# # 메서드 호출
# red_been.introduce()
# # 이건 팥 붕어빵이고, 300원 입니다.

# 이번 시간까지 진행
    # 자유롭게 클래스 생성
    # 타입 힌트, 반환 힌트, 독스트링
    # 속성 3, 메서드 2, 객체 2, 메서드 호출

class Coffee:
    def __init__(self, menu: str, temperature: str, extra_order: str) -> None:
        """
            menu (_type_): 주문 메뉴 명_\n
            temperature (_type_): Hot 또는 Ice_\n
            extra_order (_type_): 추가 주문
        """
        self.menu = menu
        self.temperature = temperature
        self.extra_order = extra_order
    
    def order(self):
        print(f"## 주문 ##\n메뉴: {self.menu}\nHot or Ice: {self.temperature}\n샷: {self.extra_order}\n")
        
    def delivery(self):
        print(f"주문하신 {self.menu} {self.temperature} {self.extra_order} 나왔습니다.\n")
        
my_coffee = Coffee("카페모카", "Ice", "휘핑 추가")

my_coffee.order()
my_coffee.delivery()