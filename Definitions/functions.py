game_running = True

import Definitions.UI as ui

def yes_no(question):
    while True:
        answer = ui.ask(question).strip().lower()
        if answer in ("yes", "no"):
            return answer
        ui.hint("Just type yes or no.")

def gameover():
    global game_running
    game_running = False
    input(ui.AQUA + "Thanks for playing! Press Enter when you're ready to leave." + ui.RESET)
    exit()