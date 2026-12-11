import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

import Definitions.combat as combat


def main(player):
    ui.typewriter ("Your torch is almost out by the time you reach the end of the tunnel.")
    ui.typewriter ("There's something written on the wall...")
    ui.magic("\n'Only those who follow the righteous path may pass', it says.\n", speed = 0.07)
    ui.danger("You're still trying to figure out what it means when you hear a loud thud behind you!")
    ui.danger(f"There's no time to react! You grab your {player.weapon} and turn around!")
    ui.danger("You're face to face with a dragon!", speed = 0.07)
    combat.fight(player,characters.Dragon())
    ui.typewriter("\nPanting heavily, you drop to your knees a little to recover.")
    player.change_stat("experience", 20)

    ui.typewriter ("You turn back towards the wall, once again wondering what it means.")
    ui.typewriter ("No matter what you do or how hard you try, you just don't seem to be able to figure it out.")
    ui.typewriter ("There is a chest nearby, so at least you don't leave empty-handed...")
    ui.typewriter ("But you still wonder which one of your choices would have led you to a better ending...\n")

    functions.gameover()