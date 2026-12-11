game_running = True

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

import Definitions.combat as combat


def main(player):
    while game_running:
        ui.typewriter ("This is almost the end of your journey, you can feel it!")
        ui.typewriter ("Just a little more...")
        ui.typewriter()
        ui.typewriter("You look down at the map, and it looks like you're finally at the right place:")
        ui.typewriter("A small opening at the side of a mountain that leads into a very dark cave.")
        ui.typewriter("Looking around, you find a reasonably dry stick and two rocks with which to light a fire.")
        player.add_item ("torch")
        ui.reward("\nYou now have a torch in your inventory!\n")
        ui.typewriter (f"You slowly go inside, a feeling of uneasiness in your stomach. Your {player.weapon} is the only thing keeping you grounded.")
        ui.danger("\nSuddenly, you hear a low growling!")
        ui.typewriter ("In the dim light of the fire, you see a huge face! Stepping back a little, you realise it's a woman's face attached to a lion's body.")
        ui.player_says("'A Sphinx!' you mutter. 'I thought they didn't exist!'")
        ui.typewriter ("\nAs the creature rises, you see an opening. You could try to run past it into the cave!")
        choice = functions.yes_no("Do you want to try and run past it?\n")

        if choice == "yes":
            ui.typewriter ("\nYou try to sprint past the massive creature, but a huge paw blocks your path.")
            ui.npc_says("'Wrong choice', growls the Sphinx.", speed = 0.07)
            combat.fight(player,characters.Sphinx())
            ui.typewriter ("\nYou barely escaped with your life!")
            ui.typewriter ("You're too afraid to scavenge for loot, so you decide to keep going forward.")
            break

        elif choice == "no":
            ui.npc_says(f"\n'Smart move, {player.name}!' says the creature. Her voice rumbles through the cave.")
            ui.player_says("'How do you know my name?' you manage to ask.")
            ui.npc_says("'I know many things', is the answer. 'Now, you must answer me this.'")
            ui.npc_says("\n'I speak without a mouth, and hear without ears. I have no body, yet I live in the wind. What am I?' she asks, her voice serene.", speed = 0.07)
            riddle = ui.ask("You can only think of three choices... 'A voice', 'A bell' or 'An echo'.\nWhich do you choose?\n").strip().lower()
            if riddle in ("an echo", "echo"):
                ui.npc_says(f"\nThe creature smiles. 'Congratulations, {player.name}! You have passed the test!'")
                ui.typewriter ("She graciously steps aside and you walk through the passage, still trembling slightly.")
                player.change_stat("experience", 10)
                break
            else:
                ui.npc_says("'Wrong answer', growls the Sphinx.", speed = 0.07)
                combat.fight(player,characters.Sphinx())
                ui.typewriter ("\nYou barely escaped with your life!")
                ui.typewriter ("You're too afraid to scavenge for loot, so you decide to keep going forward.")
                break