# Random Password Generator

A command-line Python program that builds a random password of the length you choose, with optional numbers and symbols, as many times as you like.

**Level:** Beginner

## Learning objective

Practice building a string one character at a time with a `for` loop and the `random` module, and validating user input before using it.

## Features

- Asks for the password length and only accepts whole numbers from 6 to 16.
- Always uses lowercase and uppercase letters.
- Asks whether to add numbers and symbols (`!@#$%&*?`).
- Keeps offering new passwords until you answer anything other than `y`.

## Concepts demonstrated

- `while True` loop with `break` and `continue`
- `for` loop with `range()`
- `random.choice()` to pick a random character
- Building a pool of allowed characters with string concatenation (`+` and `+=`)
- Input validation with `isdigit()` before converting with `int()`
- `.lower()` to accept `Y` as well as `y`
- Formatted output with `print()`

## How to run

Requires Python 3.

```bash
python random_password_generator.py
```

## Example usage

```text
Enter the length of your password: 10
Include numbers? (y/n): n
Include symbols? (y/n): n
Your password:  VCEtVBiNgf
Make another? (y/n): y
Enter the length of your password: 8
Include numbers? (y/n): y
Include symbols? (y/n): y
Your password:  Elrmg@XB
Make another? (y/n): n
See you later!
```

## Bugs I found and fixed

- **Crash on valid lengths:** The first version converted the length with `int()` and then called `isdigit()` on it, which only works on text. The input is now checked with `isdigit()` first and converted afterwards.
- **Length errors did not stop the program:** "too short" and "too long" printed a message but still generated a password. Each now ends with `continue`.
- **No way to quit:** The loop was missing a `break` after the goodbye message.

## Known limitations and possible improvements

- A password is not guaranteed to contain a number or symbol, even when you answered `y`. A short password can randomly miss them.
- It uses the `random` module, which is not designed for security. The `secrets` module is the proper choice for real passwords, so do not use these passwords for real accounts.
- Only `y` makes another password. The "Make another?" answer is not lowercased, so `Y` quits.
- There is no option to leave out uppercase letters or to avoid look-alike characters such as `l` and `1`.
- The password is only printed, never saved or copied.
