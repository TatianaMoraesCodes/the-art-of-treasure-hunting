import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

def shop(player):
    game_running = True
    prices = {"Health Potion": 30, "Bread": 10}

    while game_running:
        ui.info(f"You have {player.money} coins.")
        ui.typewriter ("\nThe menu reads:")
        ui.npc_says("'1 - Health Potion, 30 coins'")
        ui.npc_says("'2 - Freshly baked bread, 10 coins'\n")
        ui.typewriter ("Press 3 to leave the stall.")
        choice = ui.ask("What would you like?\n").strip()

        if choice == "1":
            item = "Health Potion"
        elif choice == "2":
            item = "Bread"
        elif choice == "3":
            ui.npc_says("\n'Safe travels!' says the young lady with a wave.")
            break
        else:
            ui.hint("\nYou must choose 1, 2 or 3.")
            continue

        price = prices[item]
        if player.money >= price:
            player.change_stat("money", -price)
            player.add_item(item)
            ui.reward(f"\nYou bought a {item}! You now have {player.inventory[item]} {item}.")
        else:
            ui.hint(f"\nYou can't afford that! A {item} costs {price} coins, and you only have {player.money}.")


def main(player):
    game_running = True
    ui.typewriter (f"Armed with your new {player.weapon} and protected by your new {player.armour}, you decide to follow the map.\n")

    def town_1():
        ui.typewriter ("You arrive at the neighbouring town, 'Pines Hollow', and make your way to the square.")
        ui.typewriter ("It's bustling with people! There are even some people singing and dancing with colourful banners!")
        ui.typewriter(f"\nThere seems to be a market going on. You need some supplies, and your pouch is heavy with {player.money} coins.")
        ui.typewriter ("You approach the local potion master.")
        ui.typewriter()
        ui.npc_says("'Good day!' says the young lady behind the counter. 'What can I get for you?'\n")

        shop(player)
        
        ui.typewriter ("\nYou still need directions, and the lady at the potions shop was too busy, so you decide to approach one of the other vendors.")
        ui.typewriter ("\nYour choices are:\nA skinny woman selling jewellery. She has a kind smile.\nA greasy looking man selling fresh fish. His beard is filled with fish scales.\nAn old man with a glass eye selling used books. The way he snarls makes you uneasy.")
        while game_running:
            clues = ui.ask("\nDo you choose jewellery, fish or books?\n").strip().lower()
            if clues == "jewellery":
                ui.typewriter ("\nYou approach the woman selling jewellery. She greets you with a kind smile.")
                ui.npc_says("'See anything you like?', she asks.")
                j1 = functions.yes_no ("\nDo you want to ask her how to get to the path shown on the map?\n")
                if j1 == "yes":
                    ui.npc_says("\n'Oh, dear...', she says. 'I'm not sure how to tell you this, but you really shouldn't...' She pretends to see someone calling for her in the distance and excuses herself.\n")
                    ui.typewriter ("\nYour bravery in asking is still rewarded!")
                    player.change_stat ("experience", 10)
                    break
                elif j1 == "no":
                    ui.typewriter ("\nYou browse absentmindedly before leaving the stall. Maybe you should try your luck elsewhere.\n")
                    player.change_stat ("experience", 3)
                    break

            elif clues == "fish":
                ui.typewriter ("\nYou approach the fish stall. The smell makes you a bit nauseous, but the vendor greets you kindly.")
                fi1 = functions.yes_no ("\nDo you want to ask him how to get to the path shown on the map?\n")
                if fi1 == "yes":
                    ui.npc_says("\n'Friend...', he says, looking you in the eye. 'Don't...' Before you can reply, he leaves.\n")
                    ui.typewriter ("\nYour bravery in asking is still rewarded!")
                    player.change_stat ("experience", 10)
                    break
                elif fi1 == "no":
                    ui.typewriter ("\nYou browse absentmindedly before leaving the stall. Maybe you should try your luck elsewhere.\n")
                    player.change_stat ("experience", 3)
                    break

            elif clues == "books":
                ui.typewriter ("\nYou approach the books stall. The vendor's one good eye sizes you up.")
                ui.npc_says("'Whaddaya want, kid?', he says.")
                fi1 = functions.yes_no ("\nDo you want to ask him how to get to the path shown on the map?\n")
                if fi1 == "yes":
                    ui.typewriter("\nA cackle emerges from his throat.")
                    ui.npc_says("'Are you sure about that? There's no going back if you do.'")
                    ui.typewriter ("\nUpon seeing your determined nod, he motions you to follow him.")
                    break
                elif fi1 == "no":
                    ui.typewriter ("\nYou browse absentmindedly before leaving the stall. Maybe you should try your luck elsewhere.\n")
                    continue
            else:
                ui.hint("Those are your only options.")
                continue
        return clues


    clues = town_1()


    def town_2():
        while game_running:
            if clues == "jewellery":
                ui.typewriter ("\nA little embarrassed, you decide to leave the town square and try to follow the map as well as you can.")
                player.change_stat ("experience", 5)
                ui.typewriter ("\nEven so, you feel slightly different after leaving.\n")
                player.check_stats()
                break
            elif clues == "fish":
                ui.typewriter ("\nMore confused than ever, you decide to put on a brave face and try to follow the map on your own.")
                player.change_stat ("experience", 5)
                ui.typewriter ("\nEven so, you feel slightly different after leaving.\n")
                player.check_stats()
                break
            elif clues == "books":
                ui.typewriter ("\nThe man takes you to an alley and faces you directly.\n'This is a dangerous path...' he says. 'Are you sure?'")
                choice6 = functions.yes_no ("\nLooking into his eye, a shiver goes down your spine. Are you sure you want to go down this path?\n")
                if choice6 == "no":
                    ui.typewriter ("\nIt's ok. No shame in giving up after all this work!")
                    functions.gameover()
                elif choice6 == "yes":
                    ui.typewriter ("\nYou nod, trembling a little. The man smiles at you.")
                    ui.npc_says("'So...', he says approvingly. 'Fate has brought us another contender.'")
                    break

    town_2()


    def secret_1():
        while game_running:
            if clues == "books":
                ui.player_says("'Another contender?', you echo, uncertain.")
                ui.npc_says("'Indeed...' The man points at your map with a grave expression. 'Many have tried to find the treasure, but none has managed to get there.'")
                ui.player_says("'Is it... Dangerous?'")
                ui.npc_says(f"'Very. You will want to keep that {player.weapon} of yours close by.'\nSensing your apprehension, his face softens a little. 'But don't worry!'")
                ui.typewriter ("The man takes you into a house and points to a chest. 'I'll willingly part with some supplies for you.'")

                player.add_item ("health potion")
                player.add_item ("health potion")
                player.add_item ("bread")
                player.add_item ("bread")
                player.add_item ("mysterious gem")
                ui.reward("\nNew items added to your inventory!\n")
                player.check_inv()
                ui.player_says("'How can I ever thank you?', you ask the man, glad you decided not to judge him by his appearance.")
                ui.npc_says("'Just...', he says. 'Just come back in one piece, will you?'")
                ui.typewriter ("You leave the town with lifted spirits and a spring in your step. This encounter made you feel lighter, more energetic.")
                player.change_stat ("stamina", 3)
                player.change_stat ("experience", 15)
                player.check_stats()
                break
            else:
                break

    secret_1()

    return clues