# Sudoku AI - System Architecture

```mermaid
flowchart TD
    A[User] --> B[Gradio Interface]
    B --> C[Input Validation]
    C --> D[Sudoku Engine]

    D --> E[Backtracking Solver]
    D --> F[MRV Solver]
    D --> G[Logic Solvers]
    D --> H[CSP Heuristics Solver]

    B --> I[Hint Solver]

    E --> J[Solution and Performance Results]
    F --> J
    G --> J
    H --> J
    I --> B

    J --> K[Results and Benchmarking]
    K --> L[CSV Reports and Graphs]

    M[Automated Tests] --> D
    M --> E
    M --> F
    M --> G
    M --> H
