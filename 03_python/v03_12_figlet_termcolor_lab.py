import pyfiglet
from termcolor import colored

# pyfiglet + colored 를 적용한 함수 정의 후 호출 

def py_figlet_colored(sentence: str, text_color: str = "yellow", background_color: str ="on_green") -> None:
    """
    입력된 문자열을 color 색상, "on_green" 배경 색상의 아스키 코드 아트로 출력합니다.
    \n 매개변수: sentence(str), text_color(str), background_color(str)
    \n 반환: None 출력만 담당
    """
    py_figlet = pyfiglet.figlet_format(sentence)
    py_colored = colored(py_figlet, text_color, background_color, ["bold"])
    print(py_colored)
    
py_figlet_colored("Happy", "blue", "on_white")
py_figlet_colored("Sad", "red", "on_blue")
#  _   _                         
# | | | | __ _ _ __  _ __  _   _ 
# | |_| |/ _` | '_ \| '_ \| | | |
# |  _  | (_| | |_) | |_) | |_| |
# |_| |_|\__,_| .__/| .__/ \__, |
            # |_|   |_|    |___/ 
# 
#  ____            _ 
# / ___|  __ _  __| |
# \___ \ / _` |/ _` |
#  ___) | (_| | (_| |
# |____/ \__,_|\__,_|