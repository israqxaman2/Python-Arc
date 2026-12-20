# Multiplication Table

A command-line Python program with a menu that prints a multiplication table for one number, all the tables from 1 to 10, or a multiplication grid.

**Level:** Beginner

## Learning objective

Practice `for` loops, including loops inside loops, and use them to print tables and a grid with aligned columns.

## Features

- A menu that keeps coming back until you choose Quit.
- **One multiplication table:** you choose the number and how far the table goes.
- **All tables from 1 to 10:** prints the tables for 1 to 10, each up to 10.
- **Multiplication grid:** you choose a size from 1 to 20 and it prints a grid with the columns lined up.
- Rejects text, negative numbers and decimals where a whole number is needed, and grid sizes outside 1 to 20.
- Rejects menu choices that do not exist.

## Concepts demonstrated

- `while True` loop with `break` and `continue`
- `for` loop with `range()`
- Nested `for` loops (the tables and the grid)
- Menu built with `if` / `elif` / `else`
- Input validation with `isdigit()` before converting with `int()`
- Chained comparison (`1 <= int(size) <= 20`)
- Formatted output with f-strings, including a fixed column width (`:4`) and `print(..., end="")`

## How to run

Requires Python 3.

```bash
python multiplication_table.py
```

## Example usage

```text
Enter your choice: 1
----One Multiplication Table----
Which number table: 7
Limit of multiplication: 5
7 X 1 = 7
7 X 2 = 14
7 X 3 = 21
7 X 4 = 28
7 X 5 = 35
```

```text
Enter your choice: 3
----Multiplication Grid----
Enter grid size (1 to 20): 5
   1   2   3   4   5
   2   4   6   8  10
   3   6   9  12  15
   4   8  12  16  20
   5  10  15  20  25
```

## Known limitations and possible improvements

- A limit of `0` in the first option is accepted and prints nothing. The check should be `int(limit) < 1`, and ideally give its own message.
- Both inputs in the first option are asked before either is checked, so a wrong first value is only reported after typing the second.
- There is no header row or column in the grid, so it is harder to read for larger sizes.
- A very large limit prints that many lines, with no upper bound.
- The validation uses `isdigit()`, which does not accept decimals or negative numbers on purpose, but some non-ASCII digit characters pass it and fail in `int()`. `try` / `except` would be more robust.
- The three options are in one block. Splitting them into functions would make the program easier to read and test.
