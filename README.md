---
# 🎲 Project 2: Craps

A terminal version of the classic dice game Craps. Enter your name, then play as many rounds as you like. The program rolls two dice, decides whether you win or lose by following the rules of the game, and keeps a scoreboard.

## How to run

Requires Python 3.6 or newer.

```
python3 craps_game.py
```

## How the game works

1. Enter your name.
2. Each round, roll two dice and look at the **first roll**:
   - Sum is **7 or 11** → you win the round.
   - Sum is **2, 3 or 12** → you lose the round.
   - Any other sum (4, 5, 6, 8, 9, 10) → that number becomes your **goal**.
3. Once a goal is set, keep rolling:
   - Roll the goal again → you win.
   - Roll a **7** → you lose.
   - Anything else (even an 11) → roll again.
4. After each round the scoreboard is shown. Type `yes` or `y` to play another round. Any other answer ends the game and shows your final results.

The game needs no choices from you during a round. The dice are rolled automatically.

## Example output

A two-round session (the dice are random, so your rolls will differ):

```
Welcome to Craps!
What is your name? Alex

========== ROUND 1 ==========
You rolled: 3 + 4 = 7

Congratulations, Alex! You won!

========== SCOREBOARD ==========
Wins:   1
Losses: 0
Games:  1
================================

Would you like to play again? (yes/no): yes

========== ROUND 2 ==========
You rolled: 3 + 1 = 4
Your goal is 4!
Keep rolling until you get your goal or a 7.
You rolled: 1 + 1 = 2
You rolled: 1 + 5 = 6
You rolled: 2 + 5 = 7

Sorry, Alex! The house won this round.

========== SCOREBOARD ==========
Wins:   1
Losses: 1
Games:  2
================================

Would you like to play again? (yes/no): no

========== FINAL RESULTS ==========
Player: Alex
Total rounds: 2
Wins: 1
Losses: 1

Thanks for playing, Alex!
```

## How the code is organized

Each function has one job, and `main()` runs the game loop.

| Function | What it does |
|---|---|
| `roll_dice()` | Rolls two dice and returns both values |
| `show_roll(die1, die2)` | Prints both dice and their sum |
| `first_roll_result(sum_dice)` | Decides whether the first roll is a win, a loss, or sets a goal |
| `play_for_goal(goal)` | Keeps rolling until the goal (win) or a 7 (lose) appears |
| `play_game()` | Plays one full round and returns `"win"` or `"lose"` |
| `show_score(wins, losses)` | Prints the scoreboard |
| `main()` | Asks for your name, runs the rounds, tracks wins and losses, and prints the final results |

```
main()
├── play_game()
│   ├── roll_dice()
│   ├── show_roll()
│   ├── first_roll_result()
│   └── play_for_goal()
│       ├── roll_dice()
│       └── show_roll()
└── show_score()
```

## What I used

- Functions with parameters and return values (including returning two values)
- `while` loops and `if` / `elif` / `else`
- The `random` module
- Variables as counters (`wins`, `losses`, `round_number`)
- User input with `input()`, `.strip()` and `.lower()`
- Docstrings and f-strings

## Known limitations

- If the name is left empty, messages read "Congratulations, ! You won!"
- A typo in the "play again" question (for example `yse`) ends the game instead of asking again
