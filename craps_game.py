"""Craps: a two-dice game played in the terminal."""

import random

def roll_dice():
   """Roll two dice and return both values."""
   die1 = random.randint(1, 6)
   die2 = random.randint(1, 6)
   return die1, die2


def show_roll(die1, die2):
    """Display both dice and their sum."""
    print(f"You rolled: {die1} + {die2} = {die1 + die2}")


def first_roll_result(sum_dice):
    """Determine the result of the first roll."""
    if sum_dice in (7 , 11):
        return "win"
    elif sum_dice in (2, 3, 12):
        return "lose"
    else:
        return "goal"


def play_for_goal(goal):
    """Roll until the goal or 7 appears."""
    while True:
        die1, die2 = roll_dice()
        show_roll(die1, die2)

        sum_dice = die1 + die2

        if sum_dice == goal:
            return "win"
        elif sum_dice == 7:
            return "lose"


def play_game():
    """Play one complete round."""
    die1, die2 = roll_dice()
    show_roll(die1, die2)

    sum_dice = die1 + die2
    result = first_roll_result(sum_dice)

    if result == "goal":
        print(f"Your goal is {sum_dice}!")
        print("Keep rolling until you get your goal or a 7.")

        result = play_for_goal(sum_dice)

    return result


def show_score(wins, losses):
    """Display the current scoreboard."""
    print("\n========== SCOREBOARD ==========")
    print(f"Wins:   {wins}")
    print(f"Losses: {losses}")
    print(f"Games:  {wins + losses}")
    print("================================")


def main():
    """Run the complete Craps game."""
    print("Welcome to Craps!")

    player_name = input("What is your name? ").strip()


    wins = 0
    losses = 0
    round_number = 1

    while True:
        print(f"\n========== ROUND {round_number} ==========")

        result = play_game()

        if result == "win":
            wins += 1
            print(f"\nCongratulations, {player_name}! You won!")
        else:
            losses += 1
            print(f"\nSorry, {player_name}! The house won this round.")

        show_score(wins, losses)

        play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()

        if play_again not in ("yes", "y"):
            break

        round_number += 1

    print("\n========== FINAL RESULTS ==========")
    print(f"Player: {player_name}")
    print(f"Total rounds: {round_number}")
    print(f"Wins: {wins}")
    print(f"Losses: {losses}")

    print(f"\nThanks for playing, {player_name}!")


if __name__ == "__main__":
    main()
