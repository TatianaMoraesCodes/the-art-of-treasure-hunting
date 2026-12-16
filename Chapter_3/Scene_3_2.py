import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

import Definitions.combat as combat

def troll_loot(player):
    ui.line("Hopefully there's something useful there...")
    player.add_item("health potion")
    player.add_item("shield")
    player.change_stat("defence", 3)
    ui.reward("\nYou found one health potion and a shield!")
    ui.info(f"The shield increases your defensive capabilities. Your defence is now {player.defence}!")
    player.check_inv()

def old_lady1(player):
    player.add_item("cloak")
    player.add_item("bread")
    player.add_item("health potion")
    player.add_item("health potion")
    player.change_stat("defence", 5)
    ui.reward("Inside the knapsack, you find a cloak, a loaf of bread and two health potions.")
    ui.info(f"The cloak increases your defensive capabilities. Your defence is now {player.defence}!")
    player.check_inv()

def old_lady2(player):
    player.add_item("cloak")
    player.add_item("broken staff")
    player.add_item("bread")
    player.add_item("health potion")
    player.add_item("health potion")
    player.change_stat("defence", 5)
    ui.reward("Inside the knapsack, you find a cloak, a broken staff, a loaf of bread and two health potions.")
    ui.info(f"The cloak increases your defensive capabilities. Your defence is now {player.defence}!")
    player.check_inv()


def main(player, clues):
    game_running = True
    ui.line("\nAfter all of that, you decide to take a breather.")
    player.change_stat ("stamina", 3)
    ui.info(f"\nYour stamina is now {player.stamina}!\n")

    ui.line("\nYou've reached a fork in the road.")

    while game_running:
        if clues in ("jewellery", "fish"):
            ui.line("It's not on the map. You have no idea what to do, but your goal is definitely straight ahead.")
            choice = functions.numbered_answers("\nDo you choose to go left or right?\n1: Left\n2: Right\n", 2)
            
            if choice == "1":
                ui.line("\nYou go left, wondering if that's the correct way to go.")
                ui.line("\nYou walk for miles until you reach what seems like a fortress by the side of the road.")
                ui.line("There are thousands of goblins working, and a troll guarding the path you must go through.")
                ui.line(f"\nYour stealth level is {player.stealth} and your stamina level is {player.stamina}.")
                choice2 = functions.numbered_answers("Do you want to sneak past the troll or try to fight it?\n1: Sneak\n2: Fight\n", 2)
                
                if choice2 == "2":
                    ui.line(f"\nYou hold on tight to your {player.weapon} and face the troll.\n")
                    combat.fight(player,characters.Troll())
                    ui.line("\nAfter defeating the troll, you just grab his knapsack and run away before the goblins can see you.")
                    player.change_stat ("experience", 10)
                    troll_loot(player)
                    break

                elif choice2 == "1":
                    
                    if player.stealth <= 1:
                        ui.danger("\nYou try to sneak past the troll, but you get caught!")
                        if player.stamina <= 9:
                            ui.danger("\nYou try to run, but he's too fast! You have no choice but to fight!\n")
                            combat.fight(player,characters.Troll())
                            ui.line("\nAfter defeating the troll, you just grab his sack and run away before the goblins can see you.")
                            player.change_stat ("experience", 10)
                            troll_loot(player)
                            break
                        else:
                            ui.line("\nYou run for it!")
                            ui.danger("The troll almost catches you. You can feel his breath on your neck!")
                            ui.reward("But you manage to get away!")
                            player.change_stat ("experience", 10)
                            break

                    else:
                        ui.reward("\nQuiet as a mouse, you sneak past the troll successfully.")
                        ui.line("In a fit of bravery, you even manage to snatch its knapsack!")
                        player.change_stat ("experience", 10)
                        troll_loot(player)
                        break

            elif choice == "2":
                ui.line("\nYou go right, wondering if that's the correct way to go.")
                ui.line("\nYou walk for miles until you find a little cottage right by the road.")
                ui.line("There's smoke coming off the chimney, and an irresistible smell of cookies.")
                ui.line(f"\nYou currently have {player.inventory.get('Bread', 0)} loaves of bread in your inventory. You're also in dire need of guidance.")
                choice2 = functions.yes_no("Do you want to try and knock on the cottage door?")

                if choice2 == "1":
                    ui.line("\nYou nervously knock on the door.")
                    ui.line("A few moments later, it creaks open, revealing an old lady.")
                    ui.npc_says("\n'Yes?' she says.")
                    ui.line("The smell that comes from inside is intoxicating.")

                    if player.level >= 5:
                        ui.line("\nYou shake your head and regain your composure.")
                        ui.player_says(f"'I'm {player.name}, and I was wondering where this path ends', you say, gesturing towards the road.")
                        ui.line("\nThe old lady gazes at the horizon before facing you again.")
                        ui.line("She looks you up and down before shaking her head slightly.")
                        ui.npc_says(f"'I will help you, {player.name}', she says. 'But I'm afraid the odds are against you.'")
                        ui.magic("\nWith a wave of her hand, she produces a knapsack and gives it to you.")
                        ui.npc_says("'You lack one special item, but I can see you have courage!' Her wrinkled smile makes you both comforted and uneasy.\n")
                        old_lady1(player)
                        ui.magic("\nYou look back up at her, but she's gone.")
                        ui.npc_says("'Remember', you hear her whisper from thin air. 'Courage!'", speed = 0.07)
                        player.change_stat ("experience", 10)
                        break

                    else:
                        ui.line("\nYou feel lightheaded, and the world fades around you.", speed = 0.07)
                        ui.line("When you wake up, curled up on a patch of grass, the stars are already out.")
                        ui.line("However, you seem to be at the same place, and all your belongings are still with you.")
                        ui.line("\nYou get up and walk carefully to a clearing. That's where you saw the cottage, but now... It's gone!")
                        ui.line("In its stead, there is a knapsack. You decide to take it.\n")
                        old_lady1(player)
                        ui.line("\nYou leave, grateful for the gifts but very uneasy.")
                        player.change_stat ("experience", 5)
                        break

                elif choice2 == "2":
                    ui.line("\nYou decide it's not worth the risk and keep on walking.")
                    ui.line("As you pass in front of the cottage, you get an uneasy feeling, as if you're being watched.")
                    ui.line("You just walk faster.", speed = 0.07)
                    break
            
            else:
                ui.hint("These are the only two options.")
                continue

        if clues == "books":
            ui.line("Looking closely at the map, you see a handwritten note attached to the back:")
            ui.npc_says("'Go right. Knock twice', it says.")
            ui.player_says("'The old man!' you whisper. 'He probably wrote this while I wasn't looking!'")
            ui.line("\nYou decide to trust him and take the path on the right.")
            ui.line("\nYou walk for miles until you find a little cottage right by the road.")
            ui.line("There's smoke coming off the chimney, and an irresistible smell of cookies.")
            ui.player_says("'Knock twice...', you mutter, gently tapping the door.")
            ui.line("A few moments later, it creaks open, revealing an old lady.")
            ui.npc_says("\n'Yes?' she says.")
            ui.line("The smell that comes from inside is intoxicating.")
            ui.player_says(f"\n'I'm {player.name}', you say. 'I was told to come here and knock twice...' Saying it out loud feels ridiculous.")
            ui.line(f"The old lady looks you up and down. 'Come in, {player.name}', she says, stepping aside. 'I just made tea.'")
            ui.npc_says("\nShe faces you directly once you're on the sofa. 'The gem. Did he give it to you?'")
            ui.line("For a moment, you have no clue what she's on about, but then you remember the mysterious gem the old man gave you.")

            g_choice = functions.yes_no("\nDo you trust her enough to give her the gem?")
            if g_choice == "2":
                ui.line("\nYou look down.")
                ui.player_says("'I have no idea what you're talking about...'")
                ui.line("You suspect she knows you're lying, but she nods anyway.")
                ui.npc_says("'I see...', she mutters.")
                ui.line("\nOnce you're done with tea, she walks you to the door and gives you a knapsack.")
                old_lady1(player)
                ui.line("\nHer smile as she hands you the items makes you wonder if you should've trusted her more...")
                ui.line("Smiling back, you thank her and go on your way.")
                player.change_stat ("experience", 10)
                player.change_stat ("stamina", 3)
                break

            elif g_choice == "1":
                ui.line("\nYou shyly hand her the gem, and she holds it up to the light, watching it glisten.")
                ui.npc_says(f"\n'Thank you for letting me see it, {player.name}!' she says.")
                ui.line("While still holding it, she hands you a knapsack.")
                ui.npc_says("'Come on! Open it!' she says.")
                old_lady2(player)
                ui.line("\nYou look up at her inquisitively, the broken staff in your hand.")
                ui.npc_says("'You'll need it! Trust me...', she says.")
                ui.line("She walks you to the door and gives you back the mysterious gem. 'Keep this close, will you?'")
                ui.line("The old lady seems determined to be cryptic, so, smiling back at her, you just thank her and go on your way.")
                player.change_stat ("experience", 20)
                player.change_stat ("stamina", 4)
                break