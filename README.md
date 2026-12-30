
# Sudoku AI – Intelligent Puzzle Solver

## Project Overview

Sudoku AI is an Artificial Intelligence project developed
to solve Sudoku puzzles using different search and logic-based
algorithms.

The project provides an interactive interface where users can
enter Sudoku puzzles, select an algorithm, view solutions,
request hints, and compare algorithm performance.

## Project Objectives

- Develop an intelligent Sudoku-solving system.
- Implement different AI search and logic techniques.
- Compare algorithms using execution time and search nodes.
- Provide hints for incomplete Sudoku puzzles.
- Detect invalid Sudoku inputs.
- Evaluate algorithm performance through experiments.

## Implemented Algorithms

1. Backtracking
2. Minimum Remaining Values (MRV)
3. Logic Solver
4. Advanced Logic Solver
5. Pointing Pairs
6. X-Wing
7. Naked Triples
8. MRV with Degree and Least Constraining Value (LCV)

## Main Features

- Interactive Sudoku interface using Gradio.
- Editable 9 × 9 Sudoku board.
- Easy, Medium, and Hard sample puzzles.
- Multiple algorithm selection.
- Sudoku solution generation.
- Sudoku hint system.
- Invalid input detection.
- Algorithm performance comparison.
- Execution-time and search-node measurements.
- Automated testing using pytest.
- Performance graphs and CSV evaluation reports.

## Technologies Used

- Python
- Google Colab
- Gradio
- Pandas
- Matplotlib
- Pytest

## Performance Evaluation

Eight algorithms were evaluated using four Sudoku puzzles.

The evaluation considered:
- Successfully solved puzzles.
- Average execution time.
- Average search nodes.
- Solving success rate.

In the current benchmark, Backtracking, MRV, and MRV with Degree and LCV solved all four puzzles. The four logic-based approaches solved two out of four puzzles.

MRV achieved a lower average execution time than ordinary Backtracking in the current benchmark.

Detailed results are saved in:

- `results/benchmark_results.csv`
- `results/algorithm_evaluation_summary.csv`

Performance graphs are stored in `results/graphs/`.

## Automated Testing

The project includes 14 automated tests.

Run the tests using:

```bash
pytest tests/ -v


## Project Team

- Aleesha Naz
- Khunsha Shahbaz
