
import time
from algorithms.sudoku_engine import (
    validate_board,
    find_empty,
    get_candidates
)


def solve_backtracking(puzzle):

    start_time = time.perf_counter()

    board = [row[:] for row in puzzle]
    nodes_explored = 0

    if not validate_board(board):
        return {
            "solved": False,
            "solution": None,
            "nodes_explored": 0,
            "execution_time": time.perf_counter() - start_time
        }

    def backtrack():

        nonlocal nodes_explored

        empty_cell = find_empty(board)

        if empty_cell is None:
            return True

        row, col = empty_cell
        candidates = sorted(get_candidates(board, row, col))

        for number in candidates:

            nodes_explored += 1
            board[row][col] = number

            if backtrack():
                return True

            board[row][col] = 0

        return False

    solved = backtrack()

    execution_time = time.perf_counter() - start_time

    return {
        "solved": solved,
        "solution": board if solved else None,
        "nodes_explored": nodes_explored,
        "execution_time": execution_time
    }
