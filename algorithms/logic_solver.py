
import time
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_logic(puzzle):

    start_time = time.perf_counter()

    board = [row[:] for row in puzzle]
    logical_steps = []
    techniques_used = {"Naked Single": 0}

    if not validate_board(board):
        return {
            "solved": False,
            "solution": None,
            "logical_steps": [],
            "techniques_used": techniques_used,
            "execution_time": time.perf_counter() - start_time
        }

    while True:

        progress = False

        for row in range(9):
            for col in range(9):

                if board[row][col] == 0:

                    candidates = get_candidates(board, row, col)

                    if len(candidates) == 0:
                        return {
                            "solved": False,
                            "solution": None,
                            "logical_steps": logical_steps,
                            "techniques_used": techniques_used,
                            "execution_time": time.perf_counter() - start_time
                        }

                    if len(candidates) == 1:

                        number = next(iter(candidates))
                        board[row][col] = number

                        logical_steps.append(
                            f"Naked Single: Placed {number} at row {row + 1}, column {col + 1}"
                        )

                        techniques_used["Naked Single"] += 1
                        progress = True

        if not progress:
            break

    solved = all(0 not in row for row in board) and validate_board(board)

    return {
        "solved": solved,
        "solution": board if solved else None,
        "logical_steps": logical_steps,
        "techniques_used": techniques_used,
        "execution_time": time.perf_counter() - start_time
    }
