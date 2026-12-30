
import time
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_csp_heuristics(puzzle):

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

    def peers(row, col):

        result = set()

        for c in range(9):
            if c != col:
                result.add((row, c))

        for r in range(9):
            if r != row:
                result.add((r, col))

        box_row = (row // 3) * 3
        box_col = (col // 3) * 3

        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if (r, c) != (row, col):
                    result.add((r, c))

        return result

    def choose_cell():

        best_cell = None
        best_candidates = None
        best_degree = -1

        for r in range(9):
            for c in range(9):

                if board[r][c] == 0:

                    possible = get_candidates(board, r, c)

                    if not possible:
                        return (r, c), set()

                    degree = sum(
                        1 for pr, pc in peers(r, c)
                        if board[pr][pc] == 0
                    )

                    if (
                        best_candidates is None
                        or len(possible) < len(best_candidates)
                        or (
                            len(possible) == len(best_candidates)
                            and degree > best_degree
                        )
                    ):
                        best_cell = (r, c)
                        best_candidates = possible
                        best_degree = degree

        return best_cell, best_candidates

    def order_values(row, col, possible):

        def impact(number):

            count = 0

            for pr, pc in peers(row, col):

                if board[pr][pc] == 0:
                    if number in get_candidates(board, pr, pc):
                        count += 1

            return count

        return sorted(possible, key=impact)

    def backtrack():

        nonlocal nodes_explored

        cell, possible = choose_cell()

        if cell is None:
            return True

        if not possible:
            return False

        row, col = cell

        for number in order_values(row, col, possible):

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
