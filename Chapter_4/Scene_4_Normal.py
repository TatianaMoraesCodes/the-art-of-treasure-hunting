game_running = True

import random

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat


def main(player):
    print ("Your torch is almost out by the time you reach the end of the tunnel.")
    print ("There's something written on the wall...")
    print ("\n'Only those who follow the righteous path may pass', it says.\n")
    print ("You're still trying to figure out what it means when you hear a loud thud behind you!")
    print (f"There's no time to react! You grab your {player.weapon} and turn around!")
    print ("You're face to face with a dragon!")
    combat.fight(player,characters.Dragon())
    print("\nPanting heavily, you drop to your knees a little to recover.")
    player.change_stat("experience", 20)

    print ("You turn back towards the wall, once again wondering what it means.")
    print ("No matter what you do or how hard you try, you just don't seem to be able to figure it out.")
    print ("There is a chest nearby, so at least you don't leave empty-handed...")
    print ("But you still wonder which one of your choices would have led you to a better ending...\n")

    functions.gameover()