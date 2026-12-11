import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

import Definitions.combat as combat


def main(player):
    ui.typewriter ("Your torch is almost out by the time you reach the end of the tunnel.")
    ui.typewriter ("There's something written on the wall...")
    ui.magic("\n'Only those who follow the righteous path may pass', it says.\n", speed = 0.07)
    ui.magic("Startled, you notice that something inside your bag is glowing, replacing the torch as a light source.")
    ui.typewriter ("You quickly take it off and set it on the floor beside you.")
    ui.typewriter ("Something's happening, and...\n")
    ui.danger("You hear a loud thud right behind you!", speed = 0.07)
    ui.danger(f"There's no time to react! You grab your {player.weapon} and turn around!")
    ui.danger("You're face to face with a dragon!", speed = 0.07)
    combat.fight(player,characters.Dragon())
    ui.typewriter("\nPanting heavily, you drop to your knees a little to recover.")
    player.change_stat("experience", 20)
    player.change_stat ("health", 100)
    ui.reward("You now have full health again!\n")

    ui.magic("You can finally turn your attention back to your bag, that is still glowing.")
    ui.typewriter ("Even though you open it very carefully, you get knocked back as something flies away from it!")
    ui.typewriter ("\nThe gem the book seller insisted you took!\n")
    player.take_item ("Mysterious Gem")
    ui.magic("It flies away and disappears into the wall, its bright glow vanishing with it.\n")
    ui.typewriter ("All you can hear is your own bated breath echo around the cave.")
    ui.typewriter ("No matter what you do or how hard you try, you just don't seem to be able to figure out how to progress.")
    ui.typewriter ("There is a chest nearby, so at least you don't leave empty-handed...")
    ui.typewriter ("But you still wonder which one of your choices would have led you to a better ending...\n")

    functions.gameover()