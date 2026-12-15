import pyfiglet
from termcolor import colored

# pyfiglet + colored를 동시에 적용된 문자를 만들어주세요!
# 적용된 문자 변수 이름 : py_color_sentence

color_sentence = pyfiglet.figlet_format("Hungry")
py_color_sentence = colored(color_sentence, "magenta", "on_white", ["bold"])
print(py_color_sentence)
#  _   _                              
# | | | |_   _ _ __   __ _ _ __ _   _ 
# | |_| | | | | '_ \ / _` | '__| | | |
# |  _  | |_| | | | | (_| | |  | |_| |
# |_| |_|\__,_|_| |_|\__, |_|   \__, |
#                    |___/      |___/ 