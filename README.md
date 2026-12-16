# 🗺️ The Art of Treasure Hunting

A cozy text adventure RPG that you play in the terminal. Follow a mysterious treasure map, meet strange characters, fight monsters, and discover where your choices lead you!

This is the final version of my first coding project. The original version works (you can find it under Releases), but it wasn't built with everyone in mind. So I went back through the whole game and asked: _who can't play this, and why?_ This version is my answer.

---

## ✨ Features

- **Branching story:** your choices change what happens, who helps you, and how the story ends
- **Three different endings:** can you find the best one?
- **Turn-based combat:** enemies announce their next move, so you can choose to attack, defend or heal
- **Character stats, levelling up and an inventory**
- **A shop and a blacksmith:** spend your coins wisely before heading into danger
- **Stat checks:** how you played earlier (sneaky or fast?) affects what you can do later
- **Accessibility settings:** screen reader mode, paced reading, typewriter effect on or off, and colours for dark screens, light screens or no colours at all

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

Every answer in the game is a number. You never have to type words, so there's nothing to spell and nothing to guess.

### Settings at the start

The very first question is **"Are you using a screen reader?"**

- **1: Yes** switches on screen reader mode and takes you straight into the game, with no more setup questions.
- **2: No** asks three short questions:
  - **Paced reading:** read one line at a time, pressing Enter for the next one
  - **Typewriter effect:** text appears letter by letter, slowing down in tense moments
  - **Colours:** for a dark screen, for a light screen, or no colours at all

**Tip:** if a fight goes badly, you can always try again!

---

## ♿ Accessibility: what I changed and why

### Numbered answers everywhere

**Before:** most answers were typed words like `left`, `sneak` or `yes`.
**Now:** every choice is a numbered list, always in the same format (`1: Left`, `2: Right`), and the question comes _after_ the options, so it's the last thing you read or hear before answering.
**Who it helps:** people with dyslexia or motor disabilities, screen reader users, and anyone who'd rather not type.

### Screen reader mode

One question at the start sets everything up for screen reader users:

- **No typewriter effect.** Text that appears letter by letter gets read out one letter at a time, or in broken fragments.
- **No colour codes.** Colour can't be heard, so it's switched off completely.
- **No decorative lines.** Lines of dashes and tildes look nice on screen, but a screen reader reads every single symbol out loud ("dash dash dash dash...").
- **No repeated stat blocks in combat.** The game used to show both fighters' full stats every turn. For a screen reader user, that was about a quarter of everything they heard in the whole game! The important numbers are still announced after every hit, and option 4 shows the full stats whenever you want them.

### Paced reading

You can read one line at a time and press Enter when you're ready for the next one. It helps if you need more time, get tired easily, or lose your place in big blocks of text.

### Colour that helps without being needed

- **Colour is never the only clue.** The words always say who's speaking, what you found, or when you're in danger. Colour just makes it quicker to spot.
- **Every colour was contrast-checked.** I checked each one against the WCAG minimum for normal text (4.5:1), on both dark and light backgrounds. Two reds in my original palette failed (including the danger text!), so I replaced them. While I was at it, I realised I had been working on dark mode all the time, which brings me to my next point.
- **Dark and light palettes.** The colours that look great on a black terminal are unreadable on a white one, so the light palette uses darker shades.
- **Colour blindness.** I simulated red-green colour blindness to see which colours become hard to tell apart.
- **No colours at all** is always an option.

### Calm by default

The game starts in plain text: no colours, no typewriter. The extras only switch on if you say yes, so the setup questions are readable whatever your screen or needs.

### Clearer choices

- **The blacksmith used to show random weapons one at a time**, sometimes the same one twice in a row. Now there's a simple menu with every option and a short description. It was fun to learn how "random" works, but annoying for the user.
- **Wrong answers get a helpful reminder** like "Just type a number from 1 to 3" instead of an error.
- **I removed extra "Press Enter to continue" steps** that didn't need to be there.

---

## 🧪 How I tested it

- **Automated playthroughs:** a test script played every possible route through the game (1,296 of them) in screen reader mode and in every combination of the other settings: almost 17,000 games, with no crashes. It also checked that screen reader mode never outputs a colour code or a decorative line, and that silly answers like `banana` or `99` are handled politely.
- **Screen reader testing:** From what I could test, it works fine with NVDA, but I'd always appreciate more the input of screen reader users!

I built this with help from Claude (an AI assistant), which served as my teacher and code tester. The design decisions, logic and story are mine.

### Known limitations

- WCAG is written for websites, not terminal games, so I used its principles as a guide rather than claiming formal conformance.
- How terminals and screen readers work together varies between Windows, Mac and Linux, so your experience may differ. I used Windows.

---

## 📁 Project structure

```
MAIN.py              Starts the game, asks the setup questions and runs the chapters in order
Chapter_1/           The woods and the tavern
Chapter_2/           The armoury and the market town
Chapter_3/           The journey through the woods
Chapter_4/           The final cave and the endings
Definitions/
    characters.py    The player class and the enemies
    combat.py        The battle system
    functions.py     Small helpers used everywhere (numbered questions, yes/no questions, game over)
    UI.py            Colours (dark, light and none), the typewriter effect, paced reading and screen reader mode
```

---

## 🧠 What I learned

- Accessibility isn't one feature. It's lots of small decisions, and each one helps a different person.
- Something that looks nice on screen (like a line of dashes) can be really annoying (or funny, I did laugh) to _hear_.
- How to check colour contrast, and why a colour that works on a dark screen can disappear on a light one.
- Using `global` to change settings from inside a function (and the bugs you get when you forget it, or when two things share a name!).
- Testing every path through a game, not just the one I usually play.

---

Made with 💛 by Tatiana Moraes!
I sincerely hope you enjoy this little project!
