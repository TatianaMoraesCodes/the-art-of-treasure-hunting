import Definitions.characters as characters

import Definitions.functions as functions

def main(player):
    game_running = True
    while game_running:
        print ("." * 50)
        print()
        print ("You arrive at the local tavern, 'The Pale Wolf'. The smell of food and the sound of music are inviting, and you take a deep breath as you settle at the bar.")
        drink = input ("\nDo you order a pint or a cup of tea?\n").strip().lower()
        if drink == "pint":
            print ("\nGood choice!")
            break
        elif drink == "tea":
            print ("\nGood choice!")
            break
        else:
            print ("\nSorry, these are the only choices.\n")
            continue

    while game_running:
        player.change_stat ("money", - 3)
        player.change_stat ("stamina", 2)
        print (f"\nThat cost 3 coins, so now you have {player.money} coins!")
        print (f"You also earned some stamina! Now your stamina is {player.stamina}!")
        break
    
    while game_running:
        print ("\nThe barkeep you're looking for emerges from the kitchen.")
        choice = functions.yes_no ("Do you call him over or wait until you finish your drink?\n")
        if choice == "no":
            print ("\nYou quietly sip and wait for him to approach you.")
            break
        elif choice == "yes":
            print ("\nHe comes over and comments on your choice of beverage. You smile before offering to buy him a drink, but he reminds you that he's working.")
            break
    
    while game_running:
        print (f"\n'So, what's up, {player.name}?' asks the barkeep.")
        choice2 = functions.yes_no ("This is your last chance. Do you want to go on with the adventure?\n")
        if choice2 == "no":
            print ("\nUnderstandable. You just chat about the weather and go back home. You toss the map away, wondering if the next one to find it will actually go after the treasure.")
            functions.gameover()
        elif choice2 == "yes":
            print ("\nThe barkeep strokes his beard and furrows his brow when you show him the map.")
            break
    
    while game_running:
        print ("\n'Yes, that's a map of the woods near my hometown', the barkeep says after considering the piece of parchment.")
        print ("'And?' you say, apprehensive. 'What's at the X?'")
        print ("'Trouble', says the barkeep simply. 'You should get better weapons if you want to go there.'")
        print ("No matter how much you question him, the barkeep still won't tell you anything, so you decide to heed his advice.")
        break