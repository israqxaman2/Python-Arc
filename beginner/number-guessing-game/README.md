# Number Guessing Game

A command-line Python game where the computer picks a secret number from 1 to 100 and you have 7 attempts to guess it. You can play as many rounds as you like, and the program remembers your best score.

**Level:** Beginner

## Learning objective

Practice loops and state: a game loop that ends on a win or when the attempts run out, an outer loop that restarts the game, and variables that either reset every round or survive between rounds.

## Features

- Picks a new random number between 1 and 100 for every round.
- Tells you whether each guess is too low or too high, and how many attempts are left.
- Rejects input that is not a whole number, and numbers outside 1 to 100, without using up an attempt.
- Asks "Play again?" after each round.
- Tracks the fewest attempts needed to win across rounds, and prints it after a new best.

## Concepts demonstrated

- The `random` module (`random.randint()`)
- Nested `while` loops, with `break` and `continue`
- Input validation with `str.isdigit()` before converting with `int()`
- A counter (`attempts`) and a flag (`won`) to track how a round ended
- A variable that starts as `None` (`best`) and is updated only when it should be
- String methods (`lower()`, `strip()`)
- Variables reset each round (`secret_number`, `attempts`) versus kept across rounds (`best`)

## How to run

Requires Python 3.

```bash
python number_guessing_game.py
```

## Example usage

The secret number was 42 in this sample round.

```text
This is a number guessing game.
Enter a number from 1 to 100: 50
Too High!:(
You have 6 attempts left.
Enter a number from 1 to 100: abc
This is not a number. Try again!
Enter a number from 1 to 100: 0
Choose between 1 and 100
Enter a number from 1 to 100: 30
Too Low!:(
You have 5 attempts left.
Enter a number from 1 to 100: 42
Yay! You Won the game!:)
Best score so far: 3 attempts
Play again? (y/n): n
```

## Bugs I found and fixed

- **Crash on non-numeric input:** the first version converted the input with `int()` before checking it, so typing `abc` crashed. It now checks with `isdigit()` first and converts afterwards.
- **Zero slipped through:** the range check used `guess < 0`, so `0` was not rejected. It now checks `guess < 1`.
- **Best score never updated:** the win/loss block was indented inside the guessing loop, so it never ran. Moving it after the loop fixed both the best score and the loss message.
- **Wrong loss message:** the `else` was attached to the best-score check, so a win that did not beat the best was reported as a loss. It now belongs to `if won:`.

## Known limitations and possible improvements

- The best score is kept only while the program is running. It resets when you close it.
- The best score is printed only when it improves, not after every win.
- The range (1 to 100) and the 7 attempts are fixed. A difficulty menu would make them choices.
- After the last wrong guess it prints "You have 0 attempts left." before the loss message.
- `if 1 <= guess <= 100:` before `attempts += 1` is redundant, because out-of-range guesses were already rejected with `continue`.
- Large numbers typed with other digit characters (such as superscripts) pass `isdigit()` but are not valid for `int()`. `try` / `except` would be more robust.
- The game logic is in one block. Splitting it into functions would make it easier to read and test.
