# Sudoku AI - Design Decisions

## 1. Programming Language

Python was selected because it provides suitable libraries for implementing search algorithms, constraint satisfaction problems, logic-based solving, and graphical interfaces.

## 2. Sudoku Representation

The Sudoku puzzle is represented as a 9x9 grid. Empty cells are represented using 0.

## 3. Solving Algorithms

Multiple algorithms were implemented to compare different solving strategies:

- Backtracking Search
- Minimum Remaining Values (MRV)
- Logic Solver
- Advanced Logic Solver
- Pointing Pairs
- X-Wing
- Naked Triples
- CSP Heuristics using MRV, Degree, and LCV

## 4. User Interface

Gradio was selected to provide an interactive interface where users can enter puzzles, select algorithms, request hints, and view solving results.

## 5. Performance Evaluation

The project records execution time, search nodes where available, and solving success. Multiple algorithms are compared using benchmark results.

## 6. Testing

Pytest was selected to test Sudoku validation, solving algorithms, and hint generation.

## 7. Project Design

The project uses separate folders for algorithms, puzzle data, interface, tests, and results to keep the implementation organized and maintainable.

## 8. Limitations

Some logic-based algorithms do not solve every benchmark puzzle. Search-node statistics are not available for every algorithm. These limitations are acknowledged in the evaluation.
