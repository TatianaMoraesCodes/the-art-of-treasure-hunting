game_running = True

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

import Definitions.combat as combat


def main(player):
    while game_running:
        ui.line("This is almost the end of your journey. You can feel it!")
        ui.line("Just a little more...")
        print()
        ui.line("You look down at the map, and it looks like you're finally at the right place:")
        ui.line("A small opening at the side of a mountain that leads into a very dark cave.")
        ui.line("Looking around, you find a reasonably dry stick and two rocks with which to light a fire.")
        player.add_item ("torch")
        ui.reward("\nYou now have a torch in your inventory!\n")
        ui.line(f"You slowly go inside, a feeling of uneasiness in your stomach. Your {player.weapon} is the only thing keeping you grounded.")
        ui.danger("\nSuddenly, you hear a low growling!")
        ui.line("In the dim light of the fire, you see a huge face! Stepping back a little, you realise it's a woman's face attached to a lion's body.")
        ui.player_says("'A Sphinx!' you mutter. 'I thought they didn't exist!'")
        ui.line("\nAs the creature rises, you see an opening. You could try to run past it into the cave!")
        choice = functions.yes_no("Do you want to try and run past it?")

        if choice == "1":
            ui.line("\nYou try to sprint past the massive creature, but a huge paw blocks your path.")
            ui.npc_says("'Wrong choice', growls the Sphinx.", speed = 0.07)
            combat.fight(player,characters.Sphinx())
            ui.line("\nYou barely escape with your life!")
            ui.line("You're too afraid to scavenge for loot, so you decide to keep going forward.")
            break

        elif choice == "2":
            ui.npc_says(f"\n'Smart move, {player.name}!' says the creature. Her voice rumbles through the cave.")
            ui.player_says("'How do you know my name?' you manage to ask.")
            ui.npc_says("'I know many things', is the answer. 'Now, you must answer me this.'")
            ui.npc_says("\n'I speak without a mouth, and hear without ears. I have no body, yet I live in the wind. What am I?' she asks, her voice serene.", speed = 0.07)
            riddle = functions.numbered_answers("You can only think of three choices... 'A voice', 'A bell' or 'An echo'.\nWhich do you choose?\n1: A voice\n2: A bell\n3: An echo\n", 3)
            if riddle == "3":
                ui.npc_says(f"\nThe creature smiles. 'Congratulations, {player.name}! You have passed the test!'")
                ui.line("She graciously steps aside and you walk through the passage, still trembling slightly.")
                player.change_stat("experience", 10)
                break
            else:
                ui.npc_says("'Wrong answer', growls the Sphinx.", speed = 0.07)
                combat.fight(player,characters.Sphinx())
                ui.line("\nYou barely escape with your life!")
                ui.line("You're too afraid to scavenge for loot, so you decide to keep going forward.")
                break