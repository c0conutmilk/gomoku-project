# Gomoku

A simple Gomoku (five in a row) game where you play against the computer. Created for ESC180 Project 2.

## Play

```bash
python main.py
```

The computer is black and moves first. Enter your move as a row (`y`) and column (`x`).

## Run the tests

```bash
python run_tests.py
```

## Folders

- `board/` – make, print, and inspect the board
- `detection/` – find open / semi-open rows and winning rows
- `ai/` – scoring and move search for the computer
- `game/` – win check, analysis, and the play loop
- `tests/` – test functions
