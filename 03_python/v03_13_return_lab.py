import pyfiglet

# def print_figlet(sentence: str) -> None: # 따로 반환하는 값이 없음
    # """
    # 입력된 물자열을 pyfiglet 형식으로 출력합니다.
    # \n매개 변수 : sentence (str)
    # \n반환값 : None (출력만 수행)
    # """
    # py_sentence = pyfiglet.figlet_format(sentence)
    # print(py_sentence)
    
def print_figlet(sentence: str): # 따로 반환하는 값이 없음
    """
    입력된 물자열을 pyfiglet 형식으로 출력합니다.
    \n매개 변수 : sentence (str)
    \n반환값 : None (출력만 수행)
    """
    py_sentence = pyfiglet.figlet_format(sentence)
    # print(py_sentence)
    return py_sentence

print_figlet("Hello")   # 값이 안 나옴

# 값 출력되도록 만들어주세요.
print(print_figlet("Umbrella Company"))
#  _   _           _              _ _       
# | | | |_ __ ___ | |__  _ __ ___| | | __ _ 
# | | | | '_ ` _ \| '_ \| '__/ _ \ | |/ _` |
# | |_| | | | | | | |_) | | |  __/ | | (_| |
#  \___/|_| |_| |_|_.__/|_|  \___|_|_|\__,_|
                                          
#   ____                                        
#  / ___|___  _ __ ___  _ __   __ _ _ __  _   _ 
# | |   / _ \| '_ ` _ \| '_ \ / _` | '_ \| | | |
# | |__| (_) | | | | | | |_) | (_| | | | | |_| |
#  \____\___/|_| |_| |_| .__/ \__,_|_| |_|\__, |
#                      |_|                |___/ 

result = print_figlet("Doomsday")
print(result)
#  ____                                _             
# |  _ \  ___   ___  _ __ ___  ___  __| | __ _ _   _ 
# | | | |/ _ \ / _ \| '_ ` _ \/ __|/ _` |/ _` | | | |
# | |_| | (_) | (_) | | | | | \__ \ (_| | (_| | |_| |
# |____/ \___/ \___/|_| |_| |_|___/\__,_|\__,_|\__, |
#                                              |___/ 