game_running = True

import Definitions.UI as ui

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat



def main():

    wbyw = functions.yes_no("Before we start, would you like the text to appear letter by letter?\n")
    if wbyw == "no":
        ui.TYPEWRITER = False
    elif wbyw == "yes":
        ui.TYPEWRITER = True

    print()

    ui.typewriter ("Welcome, friend!")
    player_name = ui.ask("What is your name?\n")

    player = characters.MC (player_name)

    ui.typewriter (f"\nHello, {player.name}!")


    print()

    ui.title("-"*9)
    ui.title("CHAPTER 1")
    ui.title("-"*9)

    print()

    from Chapter_1 import Scene_1_1
    Scene_1_1.main(player)

    from Chapter_1 import Scene_1_2
    Scene_1_2.main(player)

    input(ui.GREY + "\nPress Enter to continue.\n" + ui.RESET)

    print()
    ui.title("-"*9)
    ui.title("CHAPTER 2")
    ui.title("-"*9)

    print()

    from Chapter_2 import Scene_2_1
    Scene_2_1.main(player)

    from Chapter_2 import Scene_2_2
    clues = Scene_2_2.main (player)

    input(ui.GREY + "\nPress Enter to continue.\n" + ui.RESET)

    print()
    ui.title("-"*9)
    ui.title("CHAPTER 3")
    ui.title("-"*9)

    print()

    from Chapter_3 import Scene_3_1
    Scene_3_1.main(player, clues)

    from Chapter_3 import Scene_3_2
    Scene_3_2.main(player, clues)

    input(ui.GREY + "\nPress Enter to continue.\n" + ui.RESET)

    print()
    ui.title("-"*9)
    ui.title("CHAPTER 4")
    ui.title("-"*9)

    print()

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