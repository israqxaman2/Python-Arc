# Bill Splitter

A command-line Python program that splits a restaurant bill between friends. You enter the bill, a tip percentage, the number of people and an optional service charge, and it prints the totals and what each person pays.

**Level:** Beginner

## Learning objective

Practice splitting a program into small functions that take parameters and return values, and use `try` / `except` to validate decimal input without crashing.

## Features

- Asks for the bill amount and only accepts a number greater than 0.
- Asks for the tip percentage and accepts any number from 0 to 100.
- Asks for the number of people and only accepts a whole number of at least 1.
- Asks whether there is a service charge. If you answer `yes`, it asks for the service charge percentage (0 to 100); if you answer `no`, the charge is 0.
- Prints a summary with the subtotal, tip, service charge, total bill and the amount each person pays.
- Asks again instead of crashing when the input is text, empty, negative or out of range.

## Concepts demonstrated

- Functions with parameters (`get_number(prompt)`) so one function can ask different questions
- `return` to hand a value back, including returning several values at once and unpacking them
- A `main()` function that calls the other functions in order
- `try` / `except ValueError` around `float()` to catch text that is not a number
- `while True` loop with `continue` to ask again until the input is valid
- Input validation with `isdigit()` before `int()`, and range checks for percentages
- `.strip().lower()` to accept `Yes`, `YES` or ` yes ` as `yes`
- Percentage calculations
- Formatted money output with f-strings (`:.2f`)

## How to run

Requires Python 3.

```bash
python bill_splitter.py
```

## Example usage

```text
----Bill Splitter----
Enter total bill amount: 100
Enter tip percentage: 10
Enter total number of people: 4
s there a service charge? (yes/no): no
Bill subtotal: $100.00
Tip: $10.00
Service charge: $0.00
Total bill: $110.00
Each person pays: $27.50
```

```text
----Bill Splitter----
Enter total bill amount: abc
Please enter a number like, 50 or 12.5!
Enter total bill amount: 200
Enter tip percentage: 0
Enter total number of people: 3
s there a service charge? (yes/no): yes
Enter the service charge percentage (0–100): 5
Bill subtotal: $200.00
Tip: $0.00
Service charge: $10.00
Total bill: $210.00
Each person pays: $70.00
```

## Known limitations and possible improvements

- The program runs for one bill and then stops. It has no "split another bill?" loop.
- The service charge prompt is missing a letter: it prints `s there a service charge?` instead of `Is there a service charge?`.
- If you type an invalid service charge percentage, the program goes back and asks the yes/no question again instead of just asking for the percentage again.
- The tip and the service charge are both calculated on the bill subtotal. The service charge is not added before the tip is worked out.
- Amounts are only rounded when they are printed, so the shares can add up to a cent or two off the total. For example, 120.00 split 7 ways prints `$17.14` each, which is `$119.98` in total.
- `get_percent` and the percentage check inside `get_service` repeat the same code. One shared function with minimum and maximum parameters would remove the copy.
- `isdigit()` in `get_people_count` accepts some non-ASCII digit characters that `int()` then rejects, so `try` / `except` would be more robust there.
- The program is called with a bare `main()` at the bottom. An `if __name__ == "__main__":` guard would let other files import the functions without running it.
- There are no automated tests, so it was only checked by running it with different inputs by hand.
