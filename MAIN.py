game_running = True

import random

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat



def main():
    print ("Welcome, friend!")
    player_name = input ("What is your name?\n")

    player = characters.MC (player_name)

    print (f"\nHello, {player.name}!")


    print()

    print ("-"*9)
    print ("CHAPTER 1")
    print ("-"*9)

    print ()

    from Chapter_1 import Scene_1_1
    Scene_1_1.main(player)

    from Chapter_1 import Scene_1_2
    Scene_1_2.main(player)

    input ("\nPress Enter to continue.\n")

    print()
    print ("-"*9)
    print ("CHAPTER 2")
    print ("-"*9)

    print ()

    from Chapter_2 import Scene_2_1
    Scene_2_1.main(player)

    from Chapter_2 import Scene_2_2
    clues = Scene_2_2.main (player)

    input ("\nPress Enter to continue.\n")

    print()
    print ("-"*9)
    print ("CHAPTER 3")
    print ("-"*9)

    print ()

    from Chapter_3 import Scene_3_1
    Scene_3_1.main(player, clues)

    from Chapter_3 import Scene_3_2
    Scene_3_2.main(player, clues)

    input ("\nPress Enter to continue.\n")

    print()
    print ("-"*9)
    print ("CHAPTER 4")
    print ("-"*9)

    print ()

    from Chapter_4 import Scene_4_1
    Scene_4_1.main(player)

    from Chapter_4 import Scene_4_Normal, Scene_4_Gem, Scene_4_Secret
    if "Mysterious Gem" in player.inventory and "Broken Staff" in player.inventory:
        Scene_4_Secret.main(player)
    elif "Mysterious Gem" in player.inventory:
        Scene_4_Gem.main(player)
    else:
        Scene_4_Normal.main(player)


if __name__ == "__main__":
    main()