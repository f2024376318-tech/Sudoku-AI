
# Sudoku AI - AI Course Concept Mapping

This document explains how Artificial Intelligence concepts are
implemented in the Sudoku AI project.

## 1. Constraint Satisfaction Problems (CSP)

A Sudoku puzzle is a Constraint Satisfaction Problem.

- Variables: The empty cells in the Sudoku grid.
- Domains: Possible values from 1 to 9.
- Constraints: Each row, column, and 3x3 box must contain unique values.

The system checks these constraints and calculates possible
candidate values for empty cells.

Implementation:
- algorithms/sudoku_engine.py
- algorithms/csp_heuristics_solver.py

## 2. Uninformed Search

Backtracking is used to explore possible values for empty cells.
When a choice leads to an invalid board, the algorithm reverses
that choice and tries another value.

This demonstrates systematic search without using a heuristic
to select the next variable.

Implementation:
- algorithms/backtracking_solver.py

## 3. Informed Search and Heuristics

The Minimum Remaining Values (MRV) heuristic selects an empty
cell with the fewest possible candidate values.

The CSP heuristics solver also uses:

- Degree Heuristic: Selects a variable that affects the largest
  number of other unassigned variables.
- Least Constraining Value (LCV): Prefers a value that rules out
  the fewest possibilities for neighboring variables.

These strategies help guide the search process.

Implementation:
- algorithms/mrv_solver.py
- algorithms/csp_heuristics_solver.py

## 4. Logic-Based Reasoning

Logic-based techniques reduce possible values using Sudoku rules
without relying only on trial and error.

Implemented techniques include:

- Naked Singles
- Hidden Singles
- Pointing Pairs
- X-Wing
- Naked Triples

These techniques demonstrate how logical deductions can reduce
the possible values in a Sudoku puzzle.

Implementation:
- algorithms/logic_solver.py
- algorithms/advanced_logic_solver.py
- algorithms/pointing_pair_solver.py
- algorithms/x_wing_solver.py
- algorithms/naked_triples_solver.py

## 5. Integration of AI Concepts

The concepts work together in the Sudoku AI application.

1. The Sudoku engine validates the puzzle and calculates candidates.
2. Search algorithms explore possible assignments.
3. Heuristic algorithms improve variable and value selection.
4. Logic-based solvers apply deduction techniques.
5. The interface allows users to select algorithms and compare results.

This integration makes it possible to study different approaches
to the same problem.

## 6. Evaluation

The project compares solving approaches using:

- Puzzle-solving success
- Execution time
- Search nodes, where available
- Logical steps, where available

Benchmark results are stored in the results folder.

## 7. Limitations

Not every logic-based solver solves every benchmark puzzle.
Their success depends on whether the implemented techniques can
make enough deductions to complete a particular puzzle.

Search-node measurements are also unavailable for some algorithms.
These limitations are reflected in the benchmark results.
