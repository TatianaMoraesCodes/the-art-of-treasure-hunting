import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

def main(player):
    game_running = True

    ui.line("It's a sunny morning, and you decided to take a relaxing stroll through the woods.")
    ui.line("While you're there, you find a divergence in the path.")
    
    while game_running:
        choice = functions.numbered_answers(f"\nWhich path do you take, {player.name }?\n1: Left\n2: Right\n", 2)
        if choice == "1":
            ui.line("\nThere is now mud on your shoe. You go back home.")
            functions.gameover()
        elif choice == "2":
            ui.reward("\nYou find a dagger!")
            player.add_item ("dagger")
            player.change_stat ("defence", 1)
            ui.info(f"Your defence is now {player.defence}!")
            break

    while game_running:
        ui.danger("\nUh-oh... You hear a growl behind you.", speed = 0.07)
        ui.line("There's a troll sleeping in a clearing nearby. Its treasure catches your eye.")
        break

    while game_running:
        choice2 = functions.numbered_answers("\nDo you want to sneak past it to steal it or would you rather make a run for it?\n1: Sneak\n2: Run\n", 2)
        if choice2 == "1":
            ui.line("\nCatching your breath, you tiptoe your way towards the troll.")
            ui.line("The troll snores loudly just as you're reaching for the bag!")
            ui.line("Thankfully, it just rolls over and resumes sleeping.")
            ui.line("\nYou tiptoe away and give a sigh of relief.")
            player.change_stat ("stealth", 2)
            player.change_stat ("experience", 10)
            ui.info(f"Your stealth is now {player.stealth}!")
            break
            
        elif choice2 == "2":
            ui.line("\nYou run as fast as your legs carry you, waking up the troll!")
            ui.line("The last thing you see is its confused face as you slide past it with the bag on your shoulder!")
            ui.danger("A roar shakes the woods as you run away!")
            ui.line("\nYou find a clearing in which to catch your breath.")
            player.change_stat ("stamina", 2)
            player.change_stat ("experience", 10)
            ui.info(f"Your stamina is now {player.stamina}!")
            break

    while game_running:
        ui.line("\nYou decide to open the bag and examine what's inside.")
        ui.line("There are some jewels, a dagger, a... map!")
        player.change_stat ("money", 200)
        player.add_item ("map")
        ui.info(f"\nYou now have {player.money} coins!")
        ui.reward("'Map' was added to your inventory.\n")
        ui.line("Upon closer inspection, it seems to be a map of the neighbouring town. You're not too familiar with it, but you know the barkeep was born there.")
        break