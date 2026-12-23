# Python Arc

> My Python learning arc in public: projects from first scripts to larger applications, each documented and organized by level.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-learning%20in%20progress-informational)

## About

Python Arc is the record of how I am learning Python, one project at a time. Every project here is something I built myself, from the very first small programs to the more ambitious applications I'm working toward. Each project lives in its own folder with a README that explains what it does, what I was trying to learn, and what I would improve next.

The repository is organized by difficulty so the progression is easy to see. Early projects are simple on purpose; the point is to show real growth, not to look more advanced than I am.

## Python Journey

I'm learning Python from the beginning. The plan is not a fixed curriculum: I choose projects that interest me and place each one by its actual complexity.

| Level | What it means here |
|---|---|
| **Beginner** | Core language fundamentals: variables, control flow, functions, basic data structures, small command-line programs |
| **Intermediate** | Multi-file programs, file handling, object-oriented design, working with external libraries and data |
| **Advanced** | Larger applications that combine several skills, such as APIs, databases, or automation |

## Projects

Each project links to its own folder and README.

| Project | Level | Concepts | Description |
|---|---|---|---|
| [Employee Profile Formatter](beginner/employee-profile-formatter/) | Beginner | Strings, concatenation, f-strings, slicing | Script that builds an employee profile from sample data and extracts parts of an employee code with string slicing. |
| [Area and Perimeter Calculator](beginner/area-perimeter-calculator/) | Beginner | Menus, conditionals, input validation, formulas | Command-line calculator for the area and perimeter (or circumference) of a circle, triangle or rectangle. |
| [Even or Odd Checker](beginner/even-or-odd-checker/) | Beginner | Modulo operator, conditionals, user input | Command-line program that tells whether a number is even, odd, or not a whole number. |
| [Weekly Pay Calculator](beginner/pay-calculator/) | Beginner | Conditionals, user input, f-strings | Command-line calculator that works out regular pay, overtime, tax and take-home pay from hours worked and an hourly rate. |
| [Straight Line Calculator](beginner/straight-line-calculator/) | Beginner | Conditionals, edge cases, formulas | Command-line program that finds the slope, y-intercept and x-intercept of a line from two points, including vertical and horizontal lines. |
| [Kilogram and Pound Weight Converter](beginner/kg-lb-weight-converter/) | Beginner | Loops, menus, unit conversion | Command-line menu program that converts weights between kilograms and pounds, one at a time or from a comma-separated list. |
| [Number Guessing Game](beginner/number-guessing-game/) | Beginner | Random numbers, nested loops, input validation, state | Command-line game where you guess a secret number from 1 to 100 in 7 attempts, with play again and a best score across rounds. |
| [Simple Calculator](beginner/simple-calculator/) | Beginner | Menus, `while` loop, `match` / `case`, zero checks | Command-line calculator with a menu for addition, subtraction, multiplication, division and remainder that runs until you quit. |
| [Random Password Generator](beginner/random-password-generator/) | Beginner | `random.choice()`, `for` loop, string building, input validation | Command-line program that generates a random password of a chosen length, with optional numbers and symbols, until you quit. |
| [Quiz Game](beginner/quiz-game/) | Beginner | Dictionaries, `for` loop, score counting, percentages | Command-line quiz that asks five questions, checks each answer, and ends with a score, a percentage and a message. |
| [Multiplication Table](beginner/multiplication-table/) | Beginner | Nested loops, `range()`, menus, formatted columns | Command-line menu program that prints one multiplication table, all tables from 1 to 10, or a multiplication grid of a chosen size. |
| [Bill Splitter](beginner/bill-splitter/) | Beginner | Functions, parameters, return values, `try` / `except`, input validation | Command-line program that splits a restaurant bill between friends, adding a tip percentage and an optional service charge. |

## Skills & Concepts

This section lists only concepts that are demonstrated by a project in this repository. It will grow as the projects do.

- **Python fundamentals:** variables, user input, type conversion, arithmetic, modulo operator
- **Strings:** concatenation, f-strings, indexing and slicing, basic methods (`lower()`, `strip()`, `split()`, `upper()`)
- **Control flow:** `if` / `elif` / `else`, nested conditions, `match` / `case`
- **Loops:** `while` loop with `break` and `continue`, nested loops, `for` loop with `range()`
- **Input validation:** rejecting invalid values with conditions, checking with `isdigit()` before converting
- **Functions:** defining functions with parameters, returning one or several values and unpacking them, a `main()` function that calls the others
- **Error handling:** `try` / `except ValueError` around `float()` so bad input is caught instead of crashing
- **Random numbers:** `random.randint()`, `random.choice()`
- **Program state:** counters, flags, and a value kept across rounds
- **Dictionaries:** storing question and answer pairs and looping over them with `.items()`
- **Edge cases:** checking special cases (such as a vertical line or a zero divisor) before dividing
- **Formatted output:** f-strings and number formatting, fixed column widths

## Repository Structure

Projects are grouped by level. Each level folder is created when its first project arrives.

```text
python-arc/
├── README.md
├── .gitignore
├── beginner/
│   └── project-name/
│       ├── README.md
│       └── project_name.py
├── intermediate/
└── advanced/
```

Conventions:

- Project folders use descriptive `kebab-case` names, such as `random-password-generator`.
- Python files use `snake_case`.
- Every project has its own `README.md` describing what it does, how to run it, and what I learned.

## How to Explore

1. Browse the [Projects](#projects) table for an overview.
2. Open a project folder and read its README first.
3. Run a project with `python file_name.py` (each README gives the exact command).

## About the Author

I'm Israq Aman, based in Dhaka, Bangladesh. I'm a self-taught learner building skills through hands-on projects, and I'm also studying front-end development. You can find my other work on [GitHub](https://github.com/israqxaman2).
