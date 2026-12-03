# Dice Roller

## Overview

Dice Roller is a Python application made for rolling dice either from the terminal or a desktop graphical interface. It displays roll results and calculates the minimum, maximum, and expected average for a roll.

## Features

- Roll one or more dice and apply a positive or negative modifier.
- Repeat a roll R times and generate the results as a list.
- View formatted results and roll statistics in the terminal.
- Use a Tkinter GUI with preset dice, scrollable results display, statistics, and a toggleable histogram.
- Supported dice: d4, d6, d8, d10, d12, d20, and d100.

## Prerequisites

- Python 3.12 or later.
- Tkinter for the graphical interface.

Click, Rich, and Matplotlib are installed automatically with the project.

## Technologies

### Runtime

- **Python 3.12** — Application language and runtime.
- **Click** — Builds the command-line interface and entry point.
- **Rich** — Renders formatted terminal prompts and tables.
- **Tkinter** — Provides the desktop graphical interface.
- **Matplotlib** — Generates the toggleable roll-distribution histogram.

### Build and development

- **Setuptools** — Builds and packages the Python project.
- **pytest** — Runs the development test suite.

## Installation

Clone the repository, then from the project directory install the application:

```bash
python -m pip install -e .
```

After installation, the `dice-roller` command can be used in the active Python environment.

To install the optional pytest dependency as well, use the `dev` extra:

```bash
python -m pip install -e ".[dev]"
```

The `dev` extra is only for development and testing.

## Usage

The application accepts dice rolls as either a text expression in the CLI or as separate values in the GUI. A roll consists of the number of dice, the die size, and an optional modifier. You can also repeat the same roll multiple times.

### Screenshots

**Command-line interface** — Example roll results and statistics.

![Dice Roller CLI showing a sample roll and statistics](screenshots/cli.png)

**Graphical interface** — Roll controls, results, statistics, and histogram.

![Dice Roller GUI showing roll results, statistics, and histogram](screenshots/gui.png)

### CLI input

Enter expressions using either form:

```text
NdS[+M|-M]
R*NdS[+M|-M]
```

- `N` is the number of dice in each roll (1–100).
- `S` is the number of sides per die: 4, 6, 8, 10, 12, 20, or 100.
- `M` is an optional integer added to or subtracted from the dice total.
- `R` is an optional number of times to repeat the roll (1–10,000).

For example, `3d20+5` rolls three 20-sided dice and adds 5 to their total. `4*2d6-1` repeats a roll of two six-sided dice with a -1 modifier four times, producing four results. Type `exit` at the prompt to quit.

### GUI input

The GUI takes the same roll parameters through input controls:

- **Times Rolled** sets how many results to generate (1–10,000).
- **Number of Dice Rolled** sets the dice rolled for each result (1–100).
- **Dice** buttons select the die size (d4, d6, d8, d10, d12, d20, or d100).
- **Bonus (+/-)** adds a positive or negative integer modifier to each result (-100 to 100).

For example, selecting 4 times rolled, 2 dice, d6, and a bonus of -1 is equivalent to this expression: `4*2d6-1`. The interface displays each result and the minimum, maximum, and expected average for one roll. The toggleable graph shows the distribution of the results.

## Running the Application

Start the terminal interface:

```bash
dice-roller
```

Enter an expression when prompted. Type `exit` to quit.

Start the graphical interface:

```bash
dice-roller --gui
```

## Folder Structure

```text
.
├── .github/workflows/tests.yml  # GitHub Actions test workflow
├── src/dice_roller/
│   ├── core/                    # Dice rolling, expression parsing, statistics
│   ├── ui/                      # Rich terminal tables
│   ├── cli.py                   # Command-line entry point
│   └── gui.py                   # Tkinter graphical interface
├── tests/                       # Unit and interface tests
├── pyproject.toml               # Package metadata and dependencies
└── README.md
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
