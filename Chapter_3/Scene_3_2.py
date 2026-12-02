import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.combat as combat

def troll_loot(player):
    print("Hopefully there's something useful there...")
    player.add_item("health potion")
    player.add_item("shield")
    player.change_stat("defence", 3)
    print("\nYou found one health potion and a shield!")
    print(f"The shield increases your defensive capabilities. Your defence is now {player.defence}!")
    player.check_inv()

def old_lady1(player):
    player.add_item("cloak")
    player.add_item("bread")
    player.add_item("health potion")
    player.add_item("health potion")
    player.change_stat("defence", 5)
    print ("Inside the knapsack, you find a cloak, a loaf of bread and two health potions.")
    print (f"The cloak increases your defensive capabilities. Your defence is now {player.defence}!")
    player.check_inv()

def old_lady2(player):
    player.add_item("cloak")
    player.add_item("broken staff")
    player.add_item("bread")
    player.add_item("health potion")
    player.add_item("health potion")
    player.change_stat("defence", 5)
    print ("Inside the knapsack, you find a cloak, a broken staff, a loaf of bread and two health potions.")
    print (f"The cloak increases your defensive capabilities. Your defence is now {player.defence}!")
    player.check_inv()


def main(player, clues):
    game_running = True
    print ("\nAfter all of that, you decide to take a breather.")
    player.change_stat ("stamina", 3)
    print (f"\nYour stamina is now {player.stamina}!\n")

    print ("-" * 10)

    print ("\nYou've reached a fork on the road.")

    while game_running:
        if clues in ("jewellery", "fish"):
            print ("It's not on the map. You have no idea what to do, but your goal is definitely straight ahead.")
            choice = input("\nDo you choose to go left or right?\n").strip().lower()
            
            if choice == "left":
                print ("\nYou go left, wondering if that's the correct way to go.")
                print ("\nYou walk for miles until you reach what seems like a fortress by the side of the road.")
                print ("There are thousands of goblins working, and a troll guarding the path you must go through.")
                print (f"\nYour stealth level is {player.stealth} and your stamina level is {player.stamina}")
                choice2 = input("Do you want to sneak past the troll or try to fight it?\n").strip().lower()
                
                if choice2 == "fight":
                    print (f"\nYou hold on tight to your {player.weapon} and face the troll.\n")
                    combat.fight(player,characters.Troll())
                    print ("\nAfter defeating the troll, you just grab his knapsack and run away before the goblins can see you.")
                    player.change_stat ("experience", 10)
                    troll_loot(player)
                    break

                elif choice2 == "sneak":
                    
                    if player.stealth <= 1:
                        print ("\nYou try to sneak past the troll, but you were caught!")
                        if player.stamina <= 9:
                            print ("\nYou try to run, but he's too fast! You have no choice but to fight!\n")
                            combat.fight(player,characters.Troll())
                            print ("\nAfter defeating the troll, you just grab his sack and run away before the goblins can see you.")
                            player.change_stat ("experience", 10)
                            troll_loot(player)
                            break
                        else:
                            print ("\nYou run for it!")
                            print ("The troll almost caught you, you feel his breath on your neck!")
                            print ("But you managed to get away!")
                            player.change_stat ("experience", 10)
                            break

                    else:
                        print ("\nQuiet as a mouse, you sneak past the troll successfully.")
                        print ("In a fit of bravery, you even manage to snatch its knapsack!")                         
                        player.change_stat ("experience", 10)
                        troll_loot(player)
                        break
                else:
                    print ("\nSorry, these are the only choices.\n")
                    continue

            elif choice == "right":
                print ("\nYou go right, wondering if that's the correct way to go.")
                print ("\nYou walk for miles until you find a little cottage right by the road.")
                print ("There's smoke coming off the chimney, and an irresistible smell of cookies.")
                print (f"\nYou currently have {player.inventory.get('Bread', 0)} loaves of bread in your inventory. You're also in dire need of guidance.")
                choice2 = functions.yes_no("Do you want to try and knock on the cottage door?\n")

                if choice2 == "yes":
                    print ("\nYou nervously knock on the door.")
                    print ("A few moments later, it creaks open, revealing an old lady.")
                    print ("\n'Yes?', she says.")
                    print ("The smell that comes from inside is intoxicating.")

                    if player.level >= 5:
                        print ("\nYou shake your head and regain your composure.")
                        print (f"'I'm {player.name}, and I was wondering where this path ends', you say, gesturing towards the road.")
                        print ("\nThe old lady gazes at the horizon before facing you again.")
                        print ("She looks at you up and down before shaking her head slightly.")
                        print (f"'I will help you, {player.name}', she says. 'But I'm afraid the odds are against you.'")
                        print ("\nWith a wave of her hand, she produces a knapsack and gives it to you.")
                        print ("'You lack one special item, but I can see you have courage!' Her wrinkled smile makes you both comforted and uneasy.\n")
                        old_lady1(player)
                        print ("\nYou look back up at her, but she's gone.")
                        print ("'Remember', you hear her whisper from thin air. 'Courage!'")
                        player.change_stat ("experience", 10)
                        break

                    else:
                        print ("\nYou feel lightheaded, and the world fades around you.")
                        print ("When you wake up, curled up on a patch of grass, the stars are already out.")
                        print ("However, you seem to be at the same place, and all your belongings are still with you.")
                        print ("\nYou get up and walk carefully to a clearing. That's where you saw the cottage, but now... It's gone!")
                        print ("In its stead, there is a knapsack. You decide to take it.\n")
                        old_lady1(player)
                        print ("\nYou leave, grateful for the gifts but very uneasy.")
                        player.change_stat ("experience", 5)
                        break

                elif choice2 == "no":
                    print ("\nYou decide it's not worth the risk and keep on walking.")
                    print ("As you pass in front of the cottage, you get an uneasy feeling, as if you're being watched.")
                    print ("You just walk faster.")
                    break
            
            else:
                print ("These are the only two options.")
                continue

        if clues == "books":
            print ("Looking closely at the map, you see a handwritten note attached to the back:")
            print ("'Go right. Knock twice', it says.")
            print ("'The old man!', you whisper. 'He probably wrote this while I wasn't looking!'")
            print ("\nYou decide to trust him and take the path on the right.")
            print ("\nYou walk for miles until you find a little cottage right by the road.")
            print ("There's smoke coming off the chimney, and an irresistible smell of cookies.")
            print ("'Knock twice...', you mutter, gently tapping the door.")
            print ("A few moments later, it creaks open, revealing an old lady.")
            print ("\n'Yes?', she says.")
            print ("The smell that comes from inside is intoxicating.")
            print (f"\n'I'm {player.name}', you say. 'I was told to come here and knock twice...' Saying it out loud feels ridiculous.")
            print (f"The old lady looks at you up and down. 'Come in, {player.name}', she says, stepping aside. 'I just made tea.'")
            print ("\nShe faces you directly once you're on the sofa. 'The gem. Did he give it to you?'")
            print ("For a moment, you have no clue what she's on about, but then you remember the mysterious gem the old man gave you.")

            g_choice = functions.yes_no("\nDo you trust her enough to give her the gem?\n")
            if g_choice == "no":
                print ("\nYou look down. 'I have no idea what you're talking about...'")
                print ("You suspect she knows you're lying, but she nods anyway. 'I see...', she mutters.")
                print ("\nOnce you're done with tea, she walks you to the door and gives you a knapsack.")
                old_lady1(player)
                print ("\nHer smile as she hands you the items makes you wonder if you should've trusted her more...")
                print ("Smiling back, you thank her and go on your way.")
                player.change_stat ("experience", 10)
                player.change_stat ("stamina", 3)
                break

            elif g_choice == "yes":
                print ("\nYou shyly hand her the gem, and she holds it up to the light, watching it glisten.")
                print (f"\n'Thank you for letting me see it, {player.name}!', she says.")
                print ("While still holding it, she hands you a knapsack. 'Come on! Open it!', she says.")
                old_lady2(player)
                print ("\nYou look up at her inquisitively, the broken staff in your hand.")
                print ("'You'll need it! Trust me...', she says.")
                print ("She walks you to the door and gives you back the mysterious gem. 'Keep this close, will you?'")
                print ("The old lady seems determined to be cryptic so, smiling back at her, you just thank her and go on your way.")
                player.change_stat ("experience", 20)
                player.change_stat ("stamina", 4)
                break