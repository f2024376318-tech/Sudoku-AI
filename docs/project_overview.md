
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

### Hard Puzzle Results

The Hard puzzle benchmark produced the following results:

| Algorithm | Solved | Average Time (seconds) | Average Nodes |
|---|---|---:|---:|
| Backtracking | Yes | 0.170629 | 8969 |
| MRV | Yes | 0.097300 | 217 |
| Logic Solver | No | 0.000450 | Not recorded |
| Advanced Logic | No | 0.048934 | Not recorded |
| Pointing Pairs | No | 0.067424 | Not recorded |
| X-Wing | No | 0.081182 | Not recorded |
| Naked Triples | No | 0.056468 | Not recorded |
| MRV + Degree + LCV | Yes | 1.258975 | 1158 |

### Performance Analysis

- Backtracking, MRV, and MRV + Degree + LCV successfully solved the Hard puzzle.
- MRV explored only 217 nodes, compared with 8,969 nodes for Backtracking.
- MRV also had a lower average execution time than Backtracking in this benchmark.
- MRV + Degree + LCV explored fewer nodes than Backtracking but required more execution time than both Backtracking and MRV.
- The five logic-based algorithms could not independently solve this Hard puzzle using their implemented techniques.

The results show that different algorithms have different strengths.
Search-based methods were more successful on the tested difficult puzzles,
while the logic-based methods were limited by the techniques implemented.

A missing search-node value means that the algorithm did not record
a node count. It does not mean that zero nodes were explored.

## 6. Conclusion

The project demonstrates how different Artificial Intelligence
techniques can be applied to Sudoku puzzle solving.

The benchmark shows that search-based algorithms solved all
four tested puzzles, while the implemented logic-based solvers
solved two of the four puzzles.

MRV achieved a lower average execution time and explored fewer
search nodes than ordinary Backtracking in the current benchmark.

The results also demonstrate that combining search heuristics
does not automatically guarantee faster execution. Algorithm
performance depends on the puzzle and the techniques used.
