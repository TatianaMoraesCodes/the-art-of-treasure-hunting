import os
os.system("")

import re
import sys
import time


TYPEWRITER = True
SPEED = 0.02
DRAMATIC_PAUSE = 0.8

COLOUR_CODE = re.compile(r"(\033\[[0-9;]*m)")

def typewriter(text="", speed=SPEED, end="\n"):
    if not TYPEWRITER:
        print(text, end=end)
        return
    dramatic = speed > SPEED
    if dramatic:
        pause()
    for piece in COLOUR_CODE.split(text):
        if COLOUR_CODE.fullmatch(piece):
            sys.stdout.write(piece)
        else:
            for letter in piece:
                sys.stdout.write(letter)
                sys.stdout.flush()
                time.sleep(speed)
    sys.stdout.write(end)
    sys.stdout.flush()
    if dramatic:
        pause()

def pause(seconds=None):
    if seconds is None:
        seconds = DRAMATIC_PAUSE
    if TYPEWRITER:
        sys.stdout.flush()
        time.sleep(seconds)

def ask(question):
    typewriter(BLUE + question + RESET, end="")
    return input()

AQUA = "\033[1;38;5;36m"
YELLOW = "\033[38;5;220m"
ORANGE = "\033[38;5;202m"
GREEN  = "\033[38;5;118m"
BLUE = "\033[38;5;75m"
PALEGREEN = "\033[1;38;5;151m"
GOLD = "\033[38;5;222m"
GREY = "\033[38;5;245m"
PURPLE = "\033[38;5;135m"

RESET = "\033[0m"


def player_says(text, speed = SPEED):
    typewriter(YELLOW + text + RESET, speed)

def npc_says(text, speed = SPEED):
    typewriter(ORANGE + text + RESET, speed)

def reward(text, speed = SPEED):
    typewriter(GREEN + text + RESET, speed)

def question(text, speed = SPEED):
    typewriter(BLUE + text + RESET, speed)

def info(text, speed = SPEED):
    typewriter(GOLD + text + RESET, speed)

def magic(text, speed = SPEED):
    typewriter(PURPLE + text + RESET, speed)

def title(text):
    print(AQUA + text + RESET)

def title2(text):
    print(PALEGREEN + text + RESET)

def stat(text):
    print(GOLD + text + RESET)

def hint(text):
    print(GREY + text + RESET)

MAROON = "\033[1;38;5;124m"
RED  = "\033[1;38;5;160m"
ENEMYRED = "\033[38;5;210m"

def combat_title(text):
    print(MAROON + text + RESET)

def danger(text, speed = SPEED):
    typewriter(RED + text + RESET, speed)

def enemy_stats(text):
    print(ENEMYRED + text + RESET)
