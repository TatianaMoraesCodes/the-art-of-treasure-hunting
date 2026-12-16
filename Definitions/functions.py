import Definitions.UI as ui

game_running = True

def gameover():
    global game_running
    game_running = False
    input (ui.paint(ui.GREY, "Thanks for playing! Press Enter when you're ready to leave."))
    exit ()

def numbered_answers(question, amount):
    while True:
        answer = ui.ask(question).strip()
        if answer.isdigit() and 1 <= int(answer) <= amount:
            return answer
        ui.hint(f"Just type a number from 1 to {amount}.")

def yes_no(question):
    while True:
        answer = ui.ask(question + "\n1: Yes\n2: No\n").strip()
        if answer in ("1", "2"):
            return answer
        ui.hint("Just type 1 for 'yes' or 2 for 'no'.")