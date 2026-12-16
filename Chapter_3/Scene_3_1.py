import Definitions.characters as characters

import Definitions.functions as functions

import Definitions.UI as ui

import Definitions.combat as combat

def main(player, clues):

    ui.player_says("\n'Alright, then...', you say, right at the edge of the woods.")
    ui.line("The sounds of the town grow fainter and fainter behind you.\n")

    if clues in ("jewellery", "fish"):
        ui.line("Your visit to the market wasn't too helpful, but you're too stubborn to quit.")
        ui.line("\nBefore going any further, you decide to check your bag to see the things you ended up purchasing.")
        player.show_inventory()
        ui.line("That should be enough in case there's a...")
        ui.danger("\nYou hear a little giggle behind you that sends shivers down your spine.", speed = 0.07)
        ui.danger("You turn around sharply and find yourself face to face with a nasty goblin!")
        ui.line(f"Your hold on your {player.weapon} tightens as you prepare for battle.")
        combat.fight(player,characters.Goblin())
    
    
    else:
        ui.line("You now have a clearer direction, straight north.")
        ui.line("Sitting down on a fallen log, you take out your map to examine it.")
        ui.line("Gazing at the items you were given, you wonder if they'll be enough in case a...")
        ui.danger("\nYou hear a little giggle behind you that sends shivers down your spine.", speed = 0.07)
        ui.danger("You turn around sharply and find yourself face to face with a nasty goblin!")
        ui.line(f"Your hold on your {player.weapon} tightens as you prepare for battle.")
        combat.fight(player,characters.Goblin())
    
    ui.line("\nThat was quite a fight!")
    player.change_stat ("experience", 10)
    player.change_stat ("stamina", 3)
    ui.line("The goblin seems to have left some loot behind...")
    player.add_item ("health potion")
    player.add_item ("bread")
    ui.reward("\nYou found one health potion and a loaf of bread! Not bad, for a goblin!\n")
    player.check_inv()
    