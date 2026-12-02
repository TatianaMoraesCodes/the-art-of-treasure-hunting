import Definitions.characters as characters

import Definitions.functions as functions

def main(player):
    game_running = True

    print ("It's a sunny morning, and you decided to take a relaxing stroll through the woods.")
    print ("While you're there, you find a divergence in the path.")
    
    while game_running:
        choice = input (f"\nWhich path do you take, {player.name }? Left or right?\n").strip().lower()
        if choice == "left":
            print ("\nThere is now mud on your shoe. You go back home.")
            functions.gameover()
        elif choice == "right":
            print ("\nYou find a dagger!")
            player.add_item ("dagger")
            player.change_stat ("defence", 1)
            print (f"Your defence is now {player.defence}!")
            break
        else:
            print ("\nNot a choice, you gotta pick a path!\n")
            continue

    while game_running:
        print ("\nUh-oh... You hear a growl behind you.")
        print ("There's a troll sleeping in a clearing nearby. Its treasure catches your eye.")
        break

    while game_running:
        choice2 = input ("\nDo you want to sneak past it to steal it or would you rather make a run for it?\n").strip().lower()
        if choice2 == "sneak":
            print ("\nCatching your breath, you tiptoe your way towards the troll.")
            print ("The troll snores loudly just as you're reaching for the bag!")
            print ("Thankfully, it just rolls over and resumes sleeping.")
            print ("\nYou tiptoe away and give a sigh of relief.")
            player.change_stat ("stealth", 2)
            player.change_stat ("experience", 10)
            print (f"Your stealth is now {player.stealth}!")
            break
            
        elif choice2 == "run":
            print ("\nYou run as fast as your legs carry you, waking up the troll!")
            print ("The last thing you see is its confused face as you slide past it with the bag on your shoulder!")
            print ("A roar shakes the woods as you run away!")
            print ("\nYou find a clearing in which to catch your breath.")
            player.change_stat ("stamina", 2)
            player.change_stat ("experience", 10)
            print (f"Your stamina is now {player.stamina}!")
            break
        else:
            print ("\nNot a choice, you can either run or sneak!\n")
            continue

    while game_running:
        print ("\nYou decide to open the bag and examine what's inside.")
        print ("There are some jewels, a dagger, a... Map!")
        player.change_stat ("money", 200)
        player.add_item ("map")
        print (f"\nYou now have {player.money} coins!")
        print ("'Map' was added to your inventory.\n")
        print ("Upon closer inspection, it seems to be a map of the neighbouring town. You're not too familiar with it, but you know the barkeep was born there.")
        break