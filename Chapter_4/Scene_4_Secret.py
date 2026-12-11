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
    ui.danger("You hear a loud thud right behind you!")
    ui.danger(f"There's no time to react! You grab your {player.weapon} and turn around!")
    ui.danger("You're face to face with a dragon!", speed = 0.07)
    combat.fight(player,characters.Dragon())
    ui.typewriter("\nPanting heavily, you drop to your knees a little to recover.")
    player.change_stat("experience", 20)
    player.change_stat ("health", 100)
    ui.reward("You now have full health again!\n")

    ui.magic("You can finally turn your attention back to your bag, that is still glowing.")
    ui.typewriter ("Even though you open it very carefully, you get knocked back as something flies away from it!")
    ui.typewriter ("The gem the book seller insisted you took! And the staff the old lady gave you!\n")
    ui.magic("They're fusing together!", speed = 0.07)
    player.take_item ("Mysterious Gem")
    player.take_item ("broken staff")
    player.add_item ("magical staff")
    ui.magic("\nIt has turned into a magical staff!", speed = 0.07)
    ui.magic("The staff floats right before you, and you take it with trembling hands.")
    ui.typewriter ("You point it towards the back wall of the cave.")
    ui.magic("\nIn a flash of white, the wall vanishes into thin air!")
    ui.magic("\nA trove of treasures appears, and you stand frozen for a moment.")
    ui.typewriter ("Gold, jewels, books, scrolls, armour, weapons... Everything you ever wanted!")
    ui.typewriter ("With all of this, you can finally achieve your childhood dream:")
    ui.magic("\nBecome a world-renowned artist!\n")

    functions.gameover()