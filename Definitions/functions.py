game_running = True

def yes_no(question):
    while True:
        answer = input(question).strip().lower()
        if answer in ("yes", "no"):
            return answer
        print ("Just type yes or no.")

def gameover():
    global game_running
    game_running = False
    input ("Thanks for playing! Press Enter when you're ready to leave.")
    exit ()