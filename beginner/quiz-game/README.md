# Quiz Game

A command-line Python quiz that asks five general-knowledge questions, tells you whether each answer is right, and ends with your score, a percentage and a message.

**Level:** Beginner

## Learning objective

Store data in a dictionary, loop over it with `for`, and keep a score that is turned into a percentage at the end.

## Features

- Asks five questions one after another, with the questions and answers stored as data.
- Ignores capital letters and extra spaces around your answer, so `ice`, `ICE` and ` Ice ` all count.
- Says "Correct answer" or shows the right answer after each question.
- Shows your score out of the total number of questions, and the percentage.
- Prints a different message for a perfect score, 50% or more, and below 50%.
- Works with any number of questions: adding a question needs one new line in the dictionary and no other change.

## Concepts demonstrated

- Dictionary of questions and answers, looped with `.items()`
- `for` loop with two loop variables
- String methods (`lower()`, `strip()`) for comparing answers
- A counter (`score += 1`) and `len()` for the total
- Percentage calculation
- `if` / `elif` / `else` with the most specific case checked first
- Formatted output with f-strings (`:.1f`)

## How to run

Requires Python 3.

```bash
python quiz_game.py
```

## Example usage

```text
What do bees make? >>>honey
Correct answer
What planet is known as the Red Planet? >>>venus
Wrong! The answer is Mars
...
 You scored 3 out of 5
You scored 60.0% !
```

## Bugs I found and fixed

- **Wrong score:** With every answer right, the score showed `1 out of 3`. I found it by printing the score inside the loop and fixed the counter.
- **Percentage always 0.0%:** The first version calculated the percentage before the loop, when the score was still 0. A variable keeps the value it had at that moment, so the calculation now runs after the loop.
- **Total recalculated every round:** `len(questions)` was inside the loop. It now runs once, before it.

## Known limitations and possible improvements

- Every answer has to be typed exactly, apart from capitals and spaces, so `the ice` or a spelling mistake counts as wrong.
- The questions always come in the same order, and the quiz plays only once. There is no "play again".
- Two questions with the same text cannot both be stored, because dictionary keys must be unique.
- A dictionary of question and answer cannot hold multiple-choice options. A list of dictionaries would be needed for that, and for shuffling the questions.
- The questions are written into the program, so changing them means editing the code.
