game_running = True

import random

import Definitions.functions as functions

def show_stats(player, enemy):
    print(f"\n{player.name}:")
    print (f"HP - {player.health}\nStamina - {player.stamina}\nDefence - {player.defence}\nAttack - {player.attack}")
    print(f"\n{enemy.name}:")
    print (f"HP - {enemy.health}\nStamina - {enemy.stamina}\nDefence - {enemy.defence}\nAttack - {enemy.attack}")
    print()

def action(player, enemy):
    while game_running:
        choice = input ("What do you choose to do?\n1 - Attack\n2 - Defend\n3 - Heal\n4 - Show stats (this won't use up your turn)\nYour choice: ")
        if choice in ("1", "2", "3"):
            return choice
        elif choice == "4":
            show_stats(player, enemy)
        else:
            print ("You must choose 1, 2, 3 or 4.\n")

def heal(player):
    for item, amount in (("Health Potion", 20), ("Bread", 10)):
        if item in player.inventory:
            player.take_item(item)
            player.change_stat("health", amount)
            print(f"\nYou use a {item}. You now have {player.health} HP!")
            return True
    print("\nYou rummage in your bag... You don't have the necessary items!")
    return False

def enemy_move(enemy):
    move = random.choice(["heavy", "quick", "guard"])
    if move == "heavy":
         print (f"{enemy.name} prepares a heavy attack!")
         power = max(0, enemy.attack + enemy.stamina)
    elif move == "quick":
        print (f"{enemy.name} prepares a quick attack!")
        power = max(0, enemy.attack)
    elif move == "guard":
        print (f"{enemy.name} takes a defensive stance!")
        power = 0
    return move, power

def damage_calc(power, defence):
    return max(0, power - defence)




def battle(player, enemy):

    print()
    print("~" * 15)
    print("Battle starts!")
    print("~" * 15)

    while player.health > 0 and enemy.health > 0:

        show_stats(player, enemy)
        move, enemy_power = enemy_move(enemy)
        choice = action(player, enemy)

        if choice == "1":
            enemy_defence = enemy.defence
            if move == "guard":
                enemy_defence = enemy.defence + 1
            damage = damage_calc(player.attack + player.stamina, enemy_defence)
            enemy.health = max(0, enemy.health - damage)
            print (f"\nYou attack {enemy.name}!\nYou dealt {damage} damage, leaving your enemy with {enemy.health} HP!")

        elif choice == "3":
            heal(player)

        if enemy.health <= 0:
            break

        if enemy_power > 0:
            player_defence = player.defence
            if choice == "2":
                player_defence = player.defence + player.stamina
                print ("\nYou brace for impact!")
            damage = damage_calc(enemy_power, player_defence)
            player.change_stat("health", - damage)
            print (f"\nYou were dealt {damage} damage!\nYou now have {player.health} HP!")
        
        elif choice == "2":
            print ("\nYou brace for impact, but nothing happens!")

    if player.health > 0:
        print (f"\nCongratulations!\nYou've defeated {enemy.name}!")
        return "victory"
    else:
        print (f"\nYou have been defeated...")
        return "defeat"

def fight(player, enemy):
    while True:
        result = battle(player, enemy)

        if result == "victory":
            return "victory"

        retry = functions.yes_no("\nWould you like to try again?\n")
        if retry == "yes":
            player.health = player.max_health
            enemy.health = enemy.max_health
            print("\nYou recover your strength...")
            print("The battle begins again!")
        else:
            functions.gameover()