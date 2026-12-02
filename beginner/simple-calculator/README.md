# Simple Calculator

A command-line Python calculator with a menu. It performs one calculation at a time and keeps running until you choose Quit.

**Level:** Beginner

## Learning objective

Practice a `while` loop that keeps a menu running, and use `match` / `case` to choose between several operations.

## Features

- A numbered menu that comes back after every calculation until you choose Quit.
- **Addition, subtraction, multiplication and division** of two numbers, including decimals.
- **Remainder** (modulo) of two numbers.
- Division and remainder check for a second number of zero and print an error message instead of crashing.
- Menu choices that do not exist are reported as invalid.

## Concepts demonstrated

- `while True` loop with `break`
- `match` / `case` with a default `case _`
- User input with `input()` and conversion with `int()` and `float()`
- Arithmetic operators (`+`, `-`, `*`, `/`, `%`)
- Checking for zero before dividing
- Formatted output with f-strings

## How to run

Requires Python 3.10 or newer, because the program uses `match` / `case`.

```bash
python simple_calculator.py
```

## Example usage

```text
----CALCULATOR----
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Remainder
6. Quit
Enter Choice: 4
Enter 1st number: 7
Enter 2nd number: 2
----DIVISION----
Quotient: 3.5
```

## Bugs I found and fixed

- **Wrong division result:** The first version used `//` (floor division), so `7 / 2` gave `3.0` instead of `3.5`. It now uses `/`, and the result is labelled "Quotient".
- **Remainder crash:** `5 % 0` raised a `ZeroDivisionError` because only division had the zero check. Remainder now has the same check.
- **Silent invalid choice:** A menu number outside 1 to 6 did nothing. It now prints a message.

## Known limitations and possible improvements

- Typing something that is not a number, such as `abc`, crashes the program with a `ValueError`. It needs `try` / `except` handling.
- An invalid menu choice is only reported after the program has asked for both numbers. Checking the choice first would avoid that.
- There is no power or floor-division option, and no history of past calculations.
- All the logic is in one block. Functions for each operation would make it easier to read and test.
