# Sudoku AI - AI Course Concept Mapping

This document explains how AI concepts are implemented in Sudoku AI.

## 1. Constraint Satisfaction Problems (CSP)

A Sudoku puzzle is a Constraint Satisfaction Problem.

- Variables: The empty cells in the Sudoku grid.
- Domains: Possible values from 1 to 9.
- Constraints: Each row, column, and 3x3 box must contain unique values.

Implementation:
- algorithms/sudoku_engine.py
- algorithms/csp_heuristics_solver.py

## 2. Uninformed Search

Backtracking is used to explore possible values for empty cells. When a choice leads to an invalid board, the algorithm reverses that choice and tries another value.

Implementation:
- algorithms/backtracking_solver.py

## 3. Informed Search and Heuristics

The Minimum Remaining Values (MRV) heuristic selects an empty cell with the fewest possible candidate values.

The CSP heuristics solver also uses Degree and Least Constraining Value (LCV) strategies.

Implementation:
- algorithms/mrv_solver.py
- algorithms/csp_heuristics_solver.py

## 4. Logic-Based Reasoning

Logic-based techniques reduce possible values using Sudoku rules without relying only on trial and error.

Implemented techniques include:
- Naked Singles
- Hidden Singles
- Pointing Pairs
- X-Wing
- Naked Triples

Implementation:
- algorithms/logic_solver.py
- algorithms/advanced_logic_solver.py
- algorithms/pointing_pair_solver.py
- algorithms/x_wing_solver.py
- algorithms/naked_triples_solver.py

## 5. Evaluation

The project compares solving approaches using:
- Puzzle-solving success
- Execution time
- Search nodes, where available

Benchmark results are stored in the results folder.

## Limitations

Not every logic-based solver solves every benchmark puzzle. Search-node measurements are also unavailable for some algorithms. These limitations are reflected in the benchmark results.
