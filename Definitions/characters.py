import Definitions.UI as ui

import Definitions.functions as functions

class MC:
    def __init__ (self, name):
        self.name = name
        self.health = 100
        self.max_health = 100
        self.min_health = 0
        self.stealth = 1
        self.stamina = 1
        self.defence = 1
        self.attack = 1
        self.level = 1
        self.experience = 0
        self.money = 10

        self.weapon = "None"
        self.armour = "None"

        self.inventory = {}

    def take_item(self, item, amount=1):
        item = item.title()
        if item not in self.inventory:
            return
        self.inventory[item] -= amount
        if self.inventory[item] <= 0:
            del self.inventory[item]
    
    def add_item(self, item):
        item = item.title()
        self.inventory[item] = self.inventory.get(item, 0) + 1

    def show_inventory(self):
        ui.title2("\n" + "-" * 10)
        ui.title2("Inventory:")
        ui.title2("-" * 10)
        for item, quantity in self.inventory.items():
            ui.stat(f"{item}: {quantity}")

    def change_stat(self, stat, amount):
        allowed_stats = ("health", "stealth", "stamina", "defence","attack", "experience", "money", "level")
        if stat not in allowed_stats:
            raise ValueError(f"{stat} is not a valid stat!")
        current_value = getattr(self, stat)
        new_value = max(0, current_value + amount)
        if stat == "health":
            new_value = min(self.max_health, new_value)
        setattr(self, stat, new_value)
        if stat == "experience":
            while self.experience >= 10:
                self.experience -= 10
                self.level += 1
                self.health = self.max_health
                ui.reward(f"\nLevel up! You are now level {self.level}!\nYour health has also been replenished!\n")

    def show_stats (self):
        ui.title2("\n" + "-" * 16)
        ui.title2("Character Stats:")
        ui.title2("-" * 16)
        ui.stat(f"Name: {self.name}")
        ui.stat(f"Health: {self.health}/{self.max_health}")
        ui.stat(f"Stealth: {self.stealth}")
        ui.stat(f"Stamina: {self.stamina}")
        ui.stat(f"Defence: {self.defence}")
        ui.stat(f"Attack: {self.attack}")
        ui.stat(f"Level: {self.level}")
        ui.stat(f"Experience: {self.experience}")
        ui.stat(f"Money: {self.money}")

    def check_stats (self):
        game_running = True
        while game_running:
            ui.typewriter()
            inv = functions.yes_no ("Would you like to check your status?\n")
            if inv == "yes":
                self.show_stats()
                ui.typewriter()
                break
            elif inv == "no":
                input (ui.GREY + "Press Enter to continue." + ui.RESET)
                ui.typewriter()
                break

    def check_inv (self):
            game_running = True
            while game_running:
                inv = functions.yes_no ("Would you like to check your inventory?\n")
                if inv == "yes":
                    self.show_inventory()
                    ui.typewriter()
                    break
                elif inv == "no":
                    input (ui.GREY + "Press Enter to continue." + ui.RESET)
                    break


#Enemies

class Troll:
    def __init__ (self):
        self.name = "Troll"
        self.health = 60
        self.max_health = 60
        self.min_health = 0
        self.stamina = 6
        self.defence = 4
        self.attack = 16

class Goblin:
    def __init__ (self):
        self.name = "Goblin"
        self.health = 50
        self.max_health = 50
        self.min_health = 0
        self.stamina = 4
        self.defence = 4
        self.attack = 14

class Sphinx:
    def __init__ (self):
        self.name = "Sphinx"
        self.health = 70
        self.max_health = 70
        self.min_health = 0
        self.stamina = 6
        self.defence = 7
        self.attack = 15

class Dragon:
    def __init__ (self):
        self.name = "Dragon"
        self.health = 80
        self.max_health = 80
        self.min_health = 0
        self.stamina = 7
        self.defence = 9
        self.attack = 17