import random

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

def main(player):
    game_running = True
    ui.typewriter ("\nYou decide to listen to the barkeep and go to the town armory. The smell of steel and fire fills your nostrils.")
    ui.npc_says("\n'Good day!' says the blacksmith. 'Looking to make or take some damage?'")
    ui.player_says("\n'Both...' you say, looking at the stock.\n")

    while game_running:
    
        dice = random.randint (1, 12)
    
        if dice >= 1 and dice <= 4:
            weapon = "iron mace"
        elif dice >= 5 and dice <= 8:
            weapon = "longbow"
        elif dice >= 9 and dice <= 12:
            weapon = "silver sword"

        article = "An" if weapon[0] in "aeiou" else "A"
        
        ui.typewriter(f"{article} {weapon} catches your eye!")
    
        purch1 = functions.yes_no ("Are you happy with this choice of weapon or do you want to keep browsing?\n")
        if purch1 == "yes":
                break
        elif purch1 == "no":
                continue

    ui.typewriter (f"\nYou choose {weapon}!\n")

    player.add_item (weapon)
    player.weapon = weapon

    while game_running:
        if weapon == "iron mace":
             player.change_stat ("attack", 10)
             player.change_stat ("money", - 8)
             break
        elif weapon == "longbow":
             player.change_stat ("attack", 7)
             player.change_stat ("money", - 5)
             break
        elif weapon == "silver sword":
             player.change_stat ("attack", 9)
             player.change_stat ("money", - 8)
             break


    ui.player_says("'As for armour...', you say, looking at the available selection.")

    while game_running:
    
        dice = random.randint (1, 12)
    
        if dice <= 5:
            armour = "heavy armour"
        elif dice >= 6:
            armour = "light armour"
    
        ui.typewriter (f"\nIt appears {armour} is available!")
    
        purch2 = functions.yes_no ("Are you happy with this choice of armour or do you want to keep browsing?\n")
        if purch2 == "yes":
            break
        elif purch2 == "no":
            continue
    
    ui.typewriter (f"\nYou choose {armour}!\n")

    player.add_item (armour)
    player.armour = armour

    while game_running:
        if armour == "heavy armour":
            player.change_stat ("defence",10)
            player.change_stat ("stealth", - 2)
            player.change_stat ("money", - 8)
            break
        elif armour == "light armour":
            player.change_stat ("defence", 8)
            player.change_stat ("stealth", - 1)
            player.change_stat ("money", - 6)
            break

    while game_running:
        ui.typewriter ("You feel different after all this shopping...")
        check = functions.yes_no ("Would you like to check your status?\n")
        if check == "yes":
            player.show_stats()
            ui.typewriter ()
            break
        elif check == "no":
            input(ui.GREY + "Press Enter to continue." + ui.RESET)
            break

    while game_running:
        check2 = functions.yes_no ("While you're at it, would you like to check your inventory?\n")
        if check2 == "yes":
            player.show_inventory()
            ui.typewriter()
            input(ui.GREY + "Press Enter to continue." + ui.RESET)
            break
        elif check2 == "no":
            input(ui.GREY + "Press Enter to continue." + ui.RESET)
            break
         
    while game_running:
        player.change_stat ("experience", 5)
        ui.typewriter ("\nYou thank the blacksmith and go on your merry way.\n")
        break