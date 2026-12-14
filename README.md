# scientific-calculator

A modular Python scientific calculator (CLI + Tkinter GUI) supporting basic arithmetic, square roots, geometry, trigonometry, floor/ceiling, powers, and logarithms.

## Project Structure

```text
.
├── calc.py                    # CLI entry point
├── gui_calc.py                # Tkinter GUI entry point
├── calculator/
│   ├── __init__.py
│   ├── operations.py          # Pure math functions and domain validation
│   └── cli.py                 # Interactive terminal menus and prompts
├── gui/
│   ├── __init__.py
│   └── app.py                 # Tkinter desktop GUI
└── tests/
    ├── test_calculator.py     # Operations and CLI tests
    └── test_gui.py            # GUI unit and widget tests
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

Run the CLI calculator:

```bash
python3 calc.py
```

Run the Tkinter GUI calculator:

```bash
python3 gui_calc.py
```

*(On Windows, you can use `py` in place of `python3`.)*

## Running Tests

Run the test suite:

```bash
python3 -m unittest discover -s tests
```

For verbose output:

```bash
python3 -m unittest discover -s tests -v
```
