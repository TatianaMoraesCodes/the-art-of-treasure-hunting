import os
os.system("")

import re
import sys
import time


TYPEWRITER = True
SPEED = 0.02
DRAMATIC_PAUSE = 0.8
paced = True

COLOUR_CODE = re.compile(r"(\033\[[0-9;]*m)")


DARK = {
    "AQUA": "\033[1;38;5;36m",
    "YELLOW": "\033[38;5;220m",
    "ORANGE": "\033[38;5;202m",
    "GREEN": "\033[38;5;118m",
    "BLUE": "\033[38;5;75m",
    "PALEGREEN": "\033[1;38;5;151m",
    "GOLD": "\033[38;5;222m",
    "GREY": "\033[38;5;245m",
    "PURPLE": "\033[38;5;135m",
    "MAROON": "\033[1;38;5;167m",
    "RED": "\033[1;38;5;197m",
    "ENEMYRED": "\033[38;5;210m",
    "RESET": "\033[0m",
}


LIGHT = {
    "AQUA": "\033[1;38;5;23m",
    "YELLOW": "\033[38;5;58m",
    "ORANGE": "\033[38;5;130m",
    "GREEN": "\033[38;5;29m",
    "BLUE": "\033[38;5;26m",
    "PALEGREEN": "\033[1;38;5;22m",
    "GOLD": "\033[38;5;24m",
    "GREY": "\033[38;5;242m",
    "PURPLE": "\033[38;5;91m",
    "MAROON": "\033[1;38;5;88m",
    "RED": "\033[1;38;5;161m",
    "ENEMYRED": "\033[38;5;125m",
    "RESET": "\033[0m",
}


NO_COLOURS = {name: "" for name in DARK}

def use_palette(palette):
    global AQUA, YELLOW, ORANGE, GREEN, BLUE, PALEGREEN, GOLD, GREY, PURPLE, MAROON, RED, ENEMYRED, RESET
    AQUA = palette["AQUA"]
    YELLOW = palette["YELLOW"]
    ORANGE = palette["ORANGE"]
    GREEN = palette["GREEN"]
    BLUE = palette["BLUE"]
    PALEGREEN = palette["PALEGREEN"]
    GOLD = palette["GOLD"]
    GREY = palette["GREY"]
    PURPLE = palette["PURPLE"]
    MAROON = palette["MAROON"]
    RED = palette["RED"]
    ENEMYRED = palette["ENEMYRED"]
    RESET = palette["RESET"]

use_palette(DARK)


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

def paint(colour, text):
    return colour + text + RESET

def show(text, speed=SPEED):
    if paced:
        typewriter(text, speed, end="")
        input()
    else:
        typewriter(text, speed)

def line(text="", speed=SPEED):
    # Plain narration
    show(text, speed)

def ask(question):
    typewriter(paint(BLUE, question), end="")
    return input()


def player_says(text, speed = SPEED):
    show(paint(YELLOW, text), speed)

def npc_says(text, speed = SPEED):
    show(paint(ORANGE, text), speed)

def reward(text, speed = SPEED):
    show(paint(GREEN, text), speed)

def question(text, speed = SPEED):
    show(paint(BLUE, text), speed)

def info(text, speed = SPEED):
    show(paint(GOLD, text), speed)

def magic(text, speed = SPEED):
    show(paint(PURPLE, text), speed)

def title(text):
    if SCREEN_READER and text.strip("-\n ") == "":
        return
    print(paint(AQUA, text))

def title2(text):
    if SCREEN_READER and text.strip("-\n ") == "":
        return
    print(paint(PALEGREEN, text))

def stat(text):
    print(paint(GOLD, text))

def hint(text):
    print(paint(GREY, text))


def combat_title(text):
    print(paint(MAROON, text))

def danger(text, speed = SPEED):
    show(paint(RED, text), speed)

def enemy_stats(text):
    print(paint(ENEMYRED, text))

SCREEN_READER = False

def screen_reader():
    global SCREEN_READER, paced, TYPEWRITER
    SCREEN_READER = True
    paced = False
    TYPEWRITER = False
    use_palette(NO_COLOURS)