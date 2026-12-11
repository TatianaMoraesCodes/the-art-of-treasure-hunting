# 🗺️ The Art of Treasure Hunting

A cozy text adventure RPG that you play in the terminal. Follow a mysterious treasure map, meet strange characters, fight monsters, and discover where your choices lead you!

This is my first coding project! I started learning Python about two months before finishing the first version.

---

## ✨ Features

- **Branching story:** your choices change what happens, who helps you, and how the story ends
- **Three different endings:** can you find the best one?
- **Turn-based combat:** enemies announce their next move, so you can choose to attack, defend or heal
- **Character stats:** health, attack, defence, stamina, stealth, level and experience
- **Levelling up:** every 10 experience points you level up and your health is fully restored
- **Inventory:** collect weapons, armour, potions and some... unusual items
- **A shop:** spend your coins wisely before heading into danger
- **Stat checks:** how you played earlier (sneaky or fast?) affects what you can do later

## ✨ What's new? ✨

- **Typewriter effect option:** words can appear one letter at a time, slower in moments of tension (it can be turned off at the beginning of the game)
- **Coloured text:** dialogue, rewards, danger and magic now have their own colour

---

## ▶️ How to play

You'll need **Python 3** installed ([download it here](https://www.python.org/downloads/)).

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:
   ```
   python MAIN.py
   ```
   (On some computers it's `python3 MAIN.py`)

The game asks you questions and you answer by typing. Most answers are a word (like `left`, `sneak` or `yes`) or a number in battles.

**Tip:** if a fight goes badly, you can always try again!

---

## ⚔️ How combat works

Each turn, the enemy shows what it's about to do:

- **Heavy attack:** hits hard
- **Quick attack:** a lighter hit
- **Defensive stance:** it attacks nothing, but is harder to hurt

Then you choose:

1. **Attack:** your attack + stamina vs. the enemy's defence
2. **Defend:** add your stamina to your defence for this turn
3. **Heal:** use a health potion or bread from your inventory
4. **Show stats:** check everyone's stats (this doesn't use up your turn)

---

## 📁 Project structure

```
MAIN.py              Starts the game and runs the chapters in order
Chapter_1/           The woods and the tavern
Chapter_2/           The armoury and the market town
Chapter_3/           The journey through the woods
Chapter_4/           The final cave and the endings
Definitions/
    characters.py    The player class and the enemies
    combat.py        The battle system
    functions.py     Small helpers used everywhere (yes/no questions, game over)
    UI.py            The text's colour code
```

---

## 🧠 What I learned

- Organising a project into folders, modules and functions instead of one huge file (yes, I do still have the huge file that started it all and yes, I love it for it's spaghetti code madness).
- Using a **class** to keep the player's stats and inventory in one place.
- Dictionaries for different things.
- Loops that keep asking until the player gives a valid answer.
- Passing information between scenes (that one was a bit of a doozey, but hey... I learned).
- Balancing a game: testing every path to make sure fights are fair and beatable (a lot of trial and error went into this one).
- Finding and fixing a _lot_ of bugs and typos! 😄
- Adding a rudimentary UI.

---

## 🔮 Future plans

- **Accessibility:** numbered choices everywhere, a screen reader mode, and paced text
- **Saving and loading** your progress
- More tidying up of the code as I keep learning

---

Made with 💛 by Tatiana Moraes!
I sincerely hope you enjoy this little project!
