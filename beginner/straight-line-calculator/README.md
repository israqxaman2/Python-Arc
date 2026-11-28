# Straight Line Calculator

A command-line Python program that takes two points and works out the slope, y-intercept and x-intercept of the straight line through them.

**Level:** Beginner

## Learning objective

Practice handling special cases with `if` / `elif` / `else`, especially checking for a division by zero before it happens, and applying the slope and intercept formulas in code.

## Features

- Reads two points: (x1, y1) and (x2, y2).
- Prints the slope, the y-intercept and the x-intercept for a normal line.
- Recognises the special cases and explains them instead of crashing:
  - the two points are the same point, so they do not define a line
  - a vertical line (undefined slope, no y-intercept unless it is the y-axis)
  - a horizontal line (no x-intercept)
  - the x-axis and the y-axis

## Concepts demonstrated

- User input with `input()` and conversion to `float`
- `if` / `elif` / `else` with nested conditions
- Checking special cases before dividing, to avoid division by zero
- Slope and intercept formulas
- Formatted output with f-strings (`:.2f` and `:g`)

## How to run

Requires Python 3.

```bash
python straight_line_calculator.py
```

## Example usage

```text
Enter two points to define a straightline:
Enter x1: 0
Enter y1: 1
Enter x2: 2
Enter y2: 5
Slope: 2.00
Y-intercept: 1.00
X-intercept: -0.50
```

```text
Enter two points to define a straightline:
Enter x1: 3
Enter y1: 0
Enter x2: 3
Enter y2: 5
This is a vertical line
Slope undefined.
Y-intercept: None
X-intercept: 3
```

## How this was built

My first version asked for a formula such as `2*x+3` and evaluated it with `eval`, which is unsafe because it can run any code typed into it. I replaced it with the two-point approach. The two-point idea and the structure of the checks were suggested to me by Claude, an AI assistant; I typed the program out and adapted the messages.

## Known limitations and possible improvements

- Typing something that is not a number (such as `abc`) crashes the program with a `ValueError`. It needs `try` / `except` handling.
- It does not print the line's equation (such as `y = 2x + 1`).
- Results are rounded to two decimal places.
- The program works on one line and then ends. Functions would make the formulas reusable.
