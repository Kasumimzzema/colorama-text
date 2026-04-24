# import colorama

# print(dir(colorama))

import colorama
from colorama import Fore, Back, Style

colorama.init()

print(Fore.BLUE + "Blue text")
print(Back.YELLOW + "Text on yellow background")
print(Style.BRIGHT + "Bright text")
print(Style.RESET_ALL + "Boring text")