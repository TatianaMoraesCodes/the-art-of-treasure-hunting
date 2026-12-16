import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

def main(player):
    game_running = True
    ui.line("\nYou decide to listen to the barkeep and go to the town armoury. The smell of steel and fire fills your nostrils.")
    ui.npc_says("\n'Good day!' says the blacksmith. 'Looking to make or take some damage?'")
    ui.player_says("\n'Both...' you say, looking at the stock.\n")


    ui.line("\nThere are only three options available.")
    weapon_choice = functions.numbered_answers("1: An iron mace, heavy and strong. It costs 8 coins.\n" 
    "2: A longbow, light and cheap. It costs 5 coins.\n"
    "3: A silver sword, very well balanced. It costs 8 coins.\n"
    "Which do you choose?\n", 3)

    if weapon_choice == "1":
        weapon = "iron mace"
        player.change_stat("attack", 10)
        player.change_stat("money", -8)
    elif weapon_choice == "2":
        weapon = "longbow"
        player.change_stat("attack", 7)
        player.change_stat("money", -5)
    elif weapon_choice == "3":
        weapon = "silver sword"
        player.change_stat("attack", 9)
        player.change_stat("money", -8)

    ui.line(f"\nYou choose the {weapon}!\n")

    player.add_item (weapon)
    player.weapon = weapon


    ui.player_says("'As for armour...', you say, looking at the available selection.")

    ui.line("\nThere are only two options available.")
    armour_choice = functions.numbered_answers("1: Heavy armour, good protection, although quite noisy. It costs 8 coins.\n"
    "2: Light armour, not too protective, but easier to sneak in. It costs 6 coins.\n"
    "Which do you choose?\n", 2)

    if armour_choice == "1":
        armour = "heavy armour"
        player.change_stat("defence", 10)
        player.change_stat("stealth", -2)
        player.change_stat("money", -8)
    elif armour_choice == "2":
        armour = "light armour"
        player.change_stat("defence", 8)
        player.change_stat("stealth", -1)
        player.change_stat("money", -6)
        
    
    ui.line(f"\nYou choose the {armour}!\n")

    player.add_item (armour)
    player.armour = armour


    while game_running:
        ui.line("You feel different after all this shopping...")
        check = functions.yes_no ("Would you like to check your status?")
        if check == "1":
            player.show_stats()
            ui.line()
            break
        elif check == "2":
            break

    while game_running:
        check2 = functions.yes_no ("While you're at it, would you like to check your inventory?")
        if check2 == "1":
            player.show_inventory()
            print()
            input (ui.paint(ui.GREY, "Press Enter to continue."))
            break
        elif check2 == "2":
            break
        
    player.change_stat ("experience", 5)
    ui.line("\nYou thank the blacksmith and go on your merry way.\n")