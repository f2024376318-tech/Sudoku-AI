# Sudoku AI - System Workflow

## 1. Application Startup

The user runs app.py, which loads the Gradio interface.

## 2. Puzzle Input

The user can select a difficulty level and load a sample Sudoku puzzle or enter a puzzle manually.

## 3. Input Validation

The system checks whether the Sudoku board is valid before attempting to solve it.

## 4. Algorithm Selection

The user selects one of the available solving algorithms:

- Backtracking
- MRV
- Logic Solver
- Advanced Logic Solver
- Pointing Pairs
- X-Wing
- Naked Triples
- CSP Heuristics

## 5. Puzzle Solving

The selected algorithm processes the Sudoku board and attempts to find a valid solution.

## 6. Hint Generation

If the user requests a hint, the hint solver identifies a possible move for an empty cell.

## 7. Result Display

The interface displays the solved puzzle, solving status, execution time, and available performance information.

## 8. Performance Evaluation

Benchmarking tools compare algorithms using execution time, search nodes where available, and solving success.

## 9. Testing

Automated tests verify Sudoku validation, solver functionality, and hint generation.
