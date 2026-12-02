game_running = True

import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat


def main(player):
    while game_running:
        print ("This is almost the end of your journey, you can feel it!")
        print ("Just a little more...")
        print()
        print("You look down at the map, and it looks like you're finally at the right place:")
        print("A small opening at the side of a mountain that leads into a very dark cave.")
        print ("Looking around, you find a reasonably dry stick and two rocks with which to light a fire.")
        player.add_item ("torch")
        print ("\nYou now have a torch in your inventory!\n")
        print (f"You slowly go inside, a feeling of uneasiness in your stomach. Your {player.weapon} is the only thing keeping you grounded.")
        print ("\nSuddenly, you hear a low growling!")
        print ("In the dim light of the fire, you see a huge face! Stepping back a little, you realise it's a woman's face attached to a lion's body.")
        print ("'A Sphinx!' you mutter. 'I thought they didn't exist!'")
        print ("\nAs the creature rises, you see an opening. You could try to run past it into the cave!")
        choice = functions.yes_no("Do you want to try and run past it?\n")

        if choice == "yes":
            print ("\nYou try to sprint past the massive creature, but a huge paw blocks your path.")
            print ("'Wrong choice', growls the Sphinx.")
            combat.fight(player,characters.Sphinx())
            print ("\nYou barely escaped with your life!")
            print ("You're too afraid to scavenge for loot, so you decide to keep going forward.")
            break

        elif choice == "no":
            print (f"\n'Smart move, {player.name}!' says the creature. Her voice rumbles through the cave.")
            print ("'How do you know my name?' you manage to ask.")
            print ("'I know many things', is the answer. 'Now, you must answer me this.'")
            print ("\n'I speak without a mouth, and hear without ears. I have no body, yet I live in the wind. What am I?' she asks, her voice serene.")
            riddle = input("You can only think of three choices... 'A voice', 'A bell' or 'An echo'.\nWhich do you choose?\n").strip().lower()
            if riddle in ("an echo", "echo"):
                print (f"\nThe creature smiles. 'Congratulations, {player.name}! You have passed the test!'")
                print ("She graciously steps aside and you walk through the passage, still trembling slightly.")
                player.change_stat("experience", 10)
                break
            else:
                print ("'Wrong answer', growls the Sphinx.")
                combat.fight(player,characters.Sphinx())
                print ("\nYou barely escaped with your life!")
                print ("You're too afraid to scavenge for loot, so you decide to keep going forward.")
                break