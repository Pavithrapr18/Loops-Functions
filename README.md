# Python Fundamentals Assignment 3

A small Python practice project covering `while` loops, `for` loops, control statements, and functions.

## Exercises

### 1. Number Guessing Game

The program chooses a random integer from 1 to 10. The player has up to three attempts to guess it. It reports whether each guess is too high or too low, rejects guesses outside the valid range, and ends with a win or try-again message.

Concepts: `while`, `else`, `break`, `continue`, and the `random` module.

### 2. Multiplication Table Generator

The program asks for a number and prints its multiplication table from 1 through 10.

Concepts: `for` loops and `range()`.

### 3. BMI Calculator

The program asks for weight in kilograms and height in meters, then calculates and displays BMI using a function.

Formula:

```text
BMI = weight (kg) / height (m)²
```

Concepts: defining and calling a function, parameters, and return values.

## Requirements

- Python 3
- No third-party packages are required

## Run the programs

From the project directory, run each script with Python. Update the example filenames below if your files use different names:

```bash
python number_guessing_game.py
python multiplication_table.py
python bmi_calculator.py
```

On some systems, use `python3` instead of `python`.

## Example output

A multiplication table for 5:

```text
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50
```

A BMI calculation for 58 kg and 1.62 m displays a BMI of approximately `22.10`.

## Repository structure

```text
.
├── number_guessing_game.py
├── multiplication_table.py
├── bmi_calculator.py
└── README.md
```

## Learning goals

- Use a `while` loop to repeat input and apply loop control statements.
- Use a `for` loop with `range()` to produce repeated calculations.
- Organize a calculation in a reusable function.
- Read user input and display formatted results.
