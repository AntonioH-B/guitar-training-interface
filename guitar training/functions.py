import os
import time
import sys
import winsound
import json
from exercicios import Exercicios_tipo

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def animated_text(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def terminar():
    animated_text(color('Sistema desligando...',cor.red))
    time.sleep(2)
    clear()
    time.sleep(2)
    sys.exit()

def color(a, b):
    return b + str(a) + cor.closed

class cor:
    blackbg = "\033[0;40m"
    redbg = "\033[0;41m"
    greenbg = "\033[0;42m"
    bluebg = "\033[0;44m"

    black = "\033[0;30m"
    red = "\033[0;31m"
    green = "\033[0;32m"
    brown = "\033[0;33m"
    blue = "\033[0;34m"
    purple = "\033[0;35m"
    cyan = "\033[0;36m"
    closed = '\033[m'
    n = ''
