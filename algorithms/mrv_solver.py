
import time
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_mrv(puzzle):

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

    def find_best_cell():

        best_cell = None
        best_candidates = None

        for row in range(9):
            for col in range(9):

                if board[row][col] == 0:

                    candidates = get_candidates(board, row, col)

                    if best_candidates is None or len(candidates) < len(best_candidates):
                        best_cell = (row, col)
                        best_candidates = candidates

                    if len(candidates) == 0:
                        return best_cell, candidates

        return best_cell, best_candidates

    def backtrack():

        nonlocal nodes_explored

        cell, candidates = find_best_cell()

        if cell is None:
            return True

        if not candidates:
            return False

        row, col = cell

        for number in sorted(candidates):

            nodes_explored += 1
            board[row][col] = number

            if backtrack():
                return True

            board[row][col] = 0

        return False

    solved = backtrack()

    return {
        "solved": solved,
        "solution": board if solved else None,
        "nodes_explored": nodes_explored,
        "execution_time": time.perf_counter() - start_time
    }
