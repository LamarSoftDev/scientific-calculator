# Text-Based Calculator

A modular Python CLI calculator supporting basic arithmetic, square roots, geometry, trigonometry, floor/ceiling, powers, and logarithms.

## Project Structure

```text
.
├── calc.py                    # Main CLI entry point
├── calculator/
│   ├── __init__.py
│   ├── operations.py          # Pure math functions and domain validation
│   └── cli.py                 # Interactive terminal menus and prompts
├── gui/                       # Future Tkinter GUI
└── tests/
    └── test_calculator.py     # Unit and CLI tests
```

## Features

1. Basic Math (`+`, `-`, `*`, `/`)
2. Square Root
3. Area of a Triangle
4. Area of a Square
5. Trigonometric Functions (`sin`, `cos`, `tan`, `asin`, `acos`, `atan`)
6. Floor
7. Ceiling
8. Power
9. Logarithm

## Usage

Run the calculator:

```bash
python3 calc.py
```

## Running Tests

Run the test suite:

```bash
python3 -m unittest discover -s tests
```

For verbose output:

```bash
python3 -m unittest discover -s tests -v
```
