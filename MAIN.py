game_running = True

import Definitions.UI as ui

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat



def main():
    ui.paced = False
    ui.TYPEWRITER = False
    ui.use_palette(ui.NO_COLOURS)

    sr = functions.yes_no ("Are you using a screen reader?")
    if sr == "1":
        ui.screen_reader()
    elif sr == "2":
        pace = functions.yes_no("\nBefore we begin, would you like to read one line at a time? You'll have to press Enter to see each new line.")
        if pace == "1":
            ui.paced = True
        elif pace =="2":
            ui.paced = False
        
        wbyw = functions.yes_no("\nAlso, would you like the text to appear letter by letter?")
        if wbyw == "1":
            ui.TYPEWRITER = True
        elif wbyw == "2":
            ui.TYPEWRITER = False
        
        colour = functions.numbered_answers("\nFinally, would you like the text to be colourful?\n1: Yes, my screen is dark\n2: Yes, my screen is light\n3: No colours\n", 3)
        if colour == "1":
            ui.use_palette(ui.DARK)
        elif colour == "2":
            ui.use_palette(ui.LIGHT)
        elif colour == "3":
            ui.use_palette(ui.NO_COLOURS)


    print ("Welcome, friend!")
    player_name = input ("What is your name?\n")

    player = characters.MC (player_name)

    print (f"\nHello, {player.name}!")


    print()

    ui.title("-"*9)
    ui.title("CHAPTER 1")
    ui.title("-"*9)

    print ()

    from Chapter_1 import Scene_1_1
    Scene_1_1.main(player)

    from Chapter_1 import Scene_1_2
    Scene_1_2.main(player)

    input (ui.paint(ui.GREY, "\nPress Enter to continue.\n"))

    print()
    ui.title("-"*9)
    ui.title("CHAPTER 2")
    ui.title("-"*9)

    print ()

    from Chapter_2 import Scene_2_1
    Scene_2_1.main(player)

    from Chapter_2 import Scene_2_2
    clues = Scene_2_2.main (player)

    input (ui.paint(ui.GREY, "\nPress Enter to continue.\n"))

    print()
    ui.title("-"*9)
    ui.title("CHAPTER 3")
    ui.title("-"*9)

    print ()

    from Chapter_3 import Scene_3_1
    Scene_3_1.main(player, clues)

    from Chapter_3 import Scene_3_2
    Scene_3_2.main(player, clues)

    input (ui.paint(ui.GREY, "\nPress Enter to continue.\n"))

    print()
    ui.title("-"*9)
    ui.title("CHAPTER 4")
    ui.title("-"*9)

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