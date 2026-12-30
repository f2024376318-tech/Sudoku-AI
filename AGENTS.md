# Sudoku AI - Development Guidelines

## Project Overview

Sudoku AI is an intelligent Sudoku puzzle-solving application developed using Python. It implements multiple search and logic-based solving algorithms and provides an interactive interface for solving puzzles and viewing performance results.

## Project Structure

- app.py: Application entry point.
- algorithms/: Sudoku-solving algorithms and benchmarking tools.
- data/: Sudoku puzzle datasets.
- interface/: Gradio-based user interface.
- tests/: Automated test cases.
- results/: Benchmark results and performance graphs.
- docs/: Project documentation.
- README.md: Project overview and instructions.

## Coding Guidelines

- Use Python for implementation.
- Keep code modular and readable.
- Use meaningful function and variable names.
- Avoid unnecessary dependencies.
- Preserve existing working functionality.
- Validate Sudoku inputs before solving.
- Do not modify the original puzzle unnecessarily.

## Testing Guidelines

- Run automated tests using `pytest tests/ -v`.
- Verify changes before considering a feature complete.
- Check that solving algorithms return valid Sudoku solutions.
- Do not report untested functionality as completed.

## Project Constraints

- Do not use paid services or API keys.
- Keep the application reproducible.
- Do not invent benchmark results.
- Document algorithm limitations honestly.
- Keep all project documentation consistent with the actual implementation.
