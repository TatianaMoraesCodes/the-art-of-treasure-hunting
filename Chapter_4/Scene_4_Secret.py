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
    print ("The gem the book seller insisted you took! And the staff the old lady gave you!\n")
    print ("They're fusing together!")
    player.take_item ("Mysterious Gem")
    player.take_item ("broken staff")
    player.add_item ("magical staff")
    print ("\nIt has turned into a magical staff!")
    print ("The staff floats right before you, and you take it with trembling hands.")
    print ("You point it towards the back wall of the cave.")
    print ("\nIn a flash of white, the wall vanishes into thin air!")
    print ("\nA trove of treasures appears, and you stand frozen for a moment.")
    print ("Gold, jewels, books, scrolls, armour, weapons... Everything you ever wanted!")
    print ("With all of this, you can finally achieve your childhood dream:")
    print ("\nBecome a world-renowned artist!\n")

    functions.gameover()