# Kilogram and Pound Weight Converter

A command-line Python program with a menu that converts weights between kilograms and pounds, as many times as you like.

**Level:** Beginner

## Learning objective

Practice loops: a `while` loop that keeps a menu running until the user quits, and `for` loops that repeat a conversion a chosen number of times.

## Features

- A menu that keeps coming back until you choose Quit.
- **Kilograms to pounds:** converts as many weights as you ask for, one after another.
- **Pounds to kilograms:** the same in the other direction.
- **List of kilograms in pounds:** converts several kilogram values typed on one line, separated by commas.
- Uses the exact conversion factor (1 lb = 0.45359237 kg) and rounds results to two decimal places.
- Rejects menu choices that do not exist.

## Concepts demonstrated

- `while True` loop with `break` and `continue`
- `for` loop with `range()`
- Menu built with `if` / `elif` / `else`
- User input with `input()` and conversion with `int()` and `float()`
- String methods (`split()`, `upper()`)
- Formatted output with f-strings (`:.2f` and `:g`)

## How to run

Requires Python 3.

```bash
python kg_lb_weight_converter.py
```

## Example usage

```text
 1. Convert Kilograms to pounds 
 2. Convert pounds to kilograms 
 3. Show kilograms-to-pounds table 
 4. Quit
 >1
How many conversions do you want? 1
Enter your weight(Kg): 70
You are 154.32 Pounds
```

```text
 >3
Enter kilograms separated by commas (e.g. 1, 2, 5): 1, 2, 5
1 kilograms = 2.20 pounds
2 kilograms = 4.41 pounds
5 kilograms = 11.02 pounds
Enter M to return to the menu or Q to quit: Q
```

## Bugs I found and fixed

- **Inaccurate conversion factor:** The first version divided by `0.45`, which gave 155.56 lb for 70 kg instead of 154.32. All three conversions now use `0.45359237`.
- **Whole numbers only:** Options 1 and 2 used `int()`, so a weight like `70.5` crashed. They now use `float()`.

## Known limitations and possible improvements

- Typing something that is not a number (such as `abc`) crashes the program with a `ValueError`. It needs `try` / `except` handling.
- A trailing comma in the list option (for example `1,2,`) also crashes.
- Negative weights are accepted and give negative results.
- The third option prints one line per weight, not a real table.
- A wrong answer to "M or Q" sends you back to the main menu instead of asking again.
- The conversion factor is typed in three places. A single named variable, and functions for each conversion, would remove the repetition.
