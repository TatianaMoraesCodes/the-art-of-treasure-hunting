import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

def main(player):
    game_running = True
    while game_running:
        ui.title("." * 50)
        print()
        ui.typewriter ("You arrive at the local tavern, 'The Pale Wolf'. The smell of food and the sound of music are inviting, and you take a deep breath as you settle at the bar.")
        drink = ui.ask("\nDo you order a pint or a cup of tea?\n").strip().lower()
        if drink == "pint":
            ui.typewriter ("\nGood choice!")
            break
        elif drink == "tea":
            ui.typewriter ("\nGood choice!")
            break
        else:
            ui.hint("\nSorry, these are the only choices.\n")
            continue

    while game_running:
        player.change_stat ("money", - 3)
        player.change_stat ("stamina", 2)
        ui.info(f"\nThat cost 3 coins, so now you have {player.money} coins!")
        ui.info(f"You also earned some stamina! Now your stamina is {player.stamina}!")
        break
    
    while game_running:
        ui.typewriter ("\nThe barkeep you're looking for emerges from the kitchen.")
        choice = functions.yes_no ("Do you call him over or wait until you finish your drink?\n")
        if choice == "no":
            ui.typewriter ("\nYou quietly sip and wait for him to approach you.")
            break
        elif choice == "yes":
            ui.typewriter ("\nHe comes over and comments on your choice of beverage. You smile before offering to buy him a drink, but he reminds you that he's working.")
            break
    
    while game_running:
        ui.npc_says(f"\n'So, what's up, {player.name}?' asks the barkeep.")
        choice2 = functions.yes_no ("This is your last chance. Do you want to go on with the adventure?\n")
        if choice2 == "no":
            ui.typewriter ("\nUnderstandable. You just chat about the weather and go back home. You toss the map away, wondering if the next one to find it will actually go after the treasure.")
            functions.gameover()
        elif choice2 == "yes":
            ui.typewriter ("\nThe barkeep strokes his beard and furrows his brow when you show him the map.")
            break
    
    while game_running:
        ui.npc_says("\n'Yes, that's a map of the woods near my hometown', the barkeep says after considering the piece of parchment.")
        ui.player_says("'And?' you say, apprehensive. 'What's at the X?'")
        ui.npc_says("'Trouble', says the barkeep simply. 'You should get better weapons if you want to go there.'")
        ui.typewriter ("No matter how much you question him, the barkeep still won't tell you anything, so you decide to heed his advice.")
        break