game_running = True

import random

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat


def main(player):
    print ("Your torch is almost out by the time you reach the end of the tunnel.")
    print ("There's something written on the wall...")
    print ("\n'Only those who follow the righteous path may pass', it says.\n")
    print ("Startled, you notice that something inside your bag is glowing, replacing the torch as a light source.")
    print ("You quickly take it off and set it on the floor beside you.")
    print ("Something's happening, and...\n")
    print ("You hear a loud thud right behind you!")
    print (f"There's no time to react! You grab your {player.weapon} and turn around!")
    print ("You're face to face with a dragon!")
    combat.fight(player,characters.Dragon())
    print("\nPanting heavily, you drop to your knees a little to recover.")
    player.change_stat("experience", 20)
    player.change_stat ("health", 100)
    print ("You now have full health again!\n")

    print ("You can finally turn your attention back to your bag, that is still glowing.")
    print ("Even though you open it very carefully, you get knocked back as something flies away from it!")
    print ("\nThe gem the book seller insisted you took!\n")
    player.take_item ("Mysterious Gem")
    print ("It flies away and disappears into the wall, its bright glow vanishing with it.\n")
    print ("All you can hear is your own bated breath echo around the cave.")
    print ("No matter what you do or how hard you try, you just don't seem to be able to figure out how to progress.")
    print ("There is a chest nearby, so at least you don't leave empty-handed...")
    print ("But you still wonder which one of your choices would have led you to a better ending...\n")

    functions.gameover()