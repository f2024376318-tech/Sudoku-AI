
# Sudoku AI

## 1. Project Introduction

Sudoku AI is an intelligent puzzle-solving system developed using Python.
It uses different Artificial Intelligence algorithms to solve Sudoku puzzles
and compare their performance.

## 2. Project Objectives

- Develop an intelligent Sudoku solver.
- Implement multiple AI algorithms.
- Compare search-based and logic-based approaches.
- Provide Sudoku hints.
- Detect invalid Sudoku inputs.
- Evaluate algorithm performance using execution time and search nodes.

## 3. Implemented Algorithms

1. Backtracking
2. Minimum Remaining Values (MRV)
3. Logic Solver
4. Advanced Logic Solver
5. Pointing Pairs
6. X-Wing
7. Naked Triples
8. MRV + Degree + Least Constraining Value (LCV)

## 4. Additional Features

- Interactive Sudoku interface using Gradio.
- Editable 9 × 9 Sudoku board.
- Sample puzzles with different difficulty levels.
- Sudoku hint system.
- Invalid puzzle detection.
- Automated testing using pytest.
- Performance comparison graphs.

## 5. Evaluation

The system was evaluated using four Sudoku puzzles:
Easy, Medium, Hard, and Expert.

Eight algorithms were compared using:
- Solving success.
- Average execution time.
- Average search nodes.
- Average logical steps.

The benchmark results are saved in:
results/benchmark_results.csv

The evaluation summary is saved in:
results/algorithm_evaluation_summary.csv

## 6. Conclusion

The project demonstrates how different Artificial Intelligence
techniques can be applied to Sudoku puzzle solving.

The benchmark shows that search-based algorithms solved all
four tested puzzles, while the implemented logic-based solvers
solved two of the four puzzles.

MRV achieved a lower average execution time than ordinary
Backtracking in the current benchmark.
