import pyfiglet

def print_figlet(sentence: str) -> None: # 따로 반환하는 값이 없음
    """
    입력된 물자열을 pyfiglet 형식으로 출력합니다.
    \n매개 변수 : sentence (str)
    \n반환값 : None (출력만 수행)
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    print(py_sentence)
    
print_figlet("Hello")
#  _   _      _ _       
# | | | | ___| | | ___  
# | |_| |/ _ \ | |/ _ \ 
# |  _  |  __/ | | (_) |
# |_| |_|\___|_|_|\___/ 
print_figlet("Happy")
print_figlet("Sky")
print_figlet("Bird")