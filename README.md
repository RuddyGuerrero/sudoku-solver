# Sudoku Solver

A Sudoku solver written in Python with a PyQt5 desktop interface. Type in a board, press **Solve**, and the program fills in the solution using backtracking.

## Features

- Solves any valid 9×9 Sudoku, including puzzles designed to defeat naive backtracking (about a second).
- Highlights in red any number that conflicts with its row, column, or 3×3 box while you type.
- Only accepts digits from 1 to 9 in each cell.
- Warns you when the board is invalid or has no solution.
- Solves in a background thread, so the window never freezes.

## Installation

Requires Python 3.8 or newer.

```bash
git clone https://github.com/RuddyGuerrero/Sudoku_Solver.git
cd Sudoku_Solver
pip install -r requirements.txt
```

## Usage

Start the desktop app:

```bash
python Sudoku_solver_gui.py
```

1. Click a cell and type a number from 1 to 9. Conflicting numbers turn red.
2. Leave the unknown cells empty.
3. Press **Solve** to fill in the board.

You can also use the solver from code. `solve` fills the board in place and returns it, or returns `None` when there is no solution (empty cells are `0`):

```python
from Sudoku import solve

solution = solve(board)  # board is a 9x9 list of lists
```

Running `python -m Sudoku.sudoku` solves and prints a sample board.

## How it works

The solver uses backtracking with the *minimum remaining values* heuristic: at each step it picks the empty cell with the fewest possible digits, tries them one by one, and undoes the choice when it reaches a dead end. Choosing the most constrained cell first discards impossible branches early, which is what makes hard puzzles fast.

## Running the tests

```bash
python -m unittest -v
```

## Project structure

```text
Sudoku/sudoku.py         Solver and validation logic
Sudoku_solver_gui.py     PyQt5 desktop app
GUI/ui_sudoku_solver.ui  Qt Designer layout
tests/                   Unit tests for the solver
```

## About Sudoku

The popular Japanese puzzle game Sudoku is based on the logical placement of numbers. An online game of logic, Sudoku doesn’t require any calculation nor special math skills; all that is needed are brains and concentration.

### How to play Sudoku

The goal of Sudoku is to fill in a $9×9$ grid with digits so that each column, row, and $3×3$ section contain the numbers between $1$ to $9$. At the beginning of the game, the $9×9$ grid will have some of the squares filled in. Your job is to use logic to fill in the missing digits and complete the grid. Don’t forget, a move is incorrect if:

* Any row contains more than one of the same number from $1$ to $9$
* Any column contains more than one of the same number from $1$ to $9$
* Any 3×3 grid contains more than one of the same number from $1$ to $9$

### Sudoku tips

* Tip 1: Look for rows, columns or $3×3$ sections that contain $5$ or more numbers. Work through the remaining empty cells, trying the numbers that have not been used. In many cases, you will find numbers that can only be placed in one position considering the other numbers that are already in its row, column, and $3×3$ grid.

* Tip 2: Break the grid up visually into $3$ columns and $3$ rows. Each large column will have $3$, $3×3$ grids and each row will have $3$, $3×3$ grids. Now, look for columns or grids that have $2$ of the same number. Logically, there must be a 3rd copy of the same number in the only remaining 9-cell section. Look at each of the remaining $9$ positions and see if you can find the location of the missing number.

## License

[MIT](LICENSE) © Ruddy Guerrero Alvarez
