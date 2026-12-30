
import time
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_pointing_pairs(puzzle):

    start_time = time.perf_counter()
    board = [row[:] for row in puzzle]

    techniques = {
        "Naked Single": 0,
        "Hidden Single": 0,
        "Pointing Pair": 0
    }

    steps = []
    eliminated = {}

    if not validate_board(board):
        return {
            "solved": False,
            "solution": None,
            "steps": steps,
            "techniques_used": techniques,
            "execution_time": time.perf_counter() - start_time
        }

    def candidates(row, col):
        key = (row, col)
        removed = eliminated.get(key, set())
        return get_candidates(board, row, col) - removed

    while True:

        progress = False

        # Naked Singles
        for row in range(9):
            for col in range(9):

                if board[row][col] == 0:
                    possible = candidates(row, col)

                    if not possible:
                        return {
                            "solved": False,
                            "solution": None,
                            "steps": steps,
                            "techniques_used": techniques,
                            "execution_time": time.perf_counter() - start_time
                        }

                    if len(possible) == 1:
                        number = next(iter(possible))
                        board[row][col] = number
                        techniques["Naked Single"] += 1
                        steps.append(
                            f"Naked Single: placed {number} at row {row + 1}, column {col + 1}"
                        )
                        progress = True
                        break

            if progress:
                break

        if progress:
            continue

        # Hidden Singles
        units = []

        for row in range(9):
            units.append([(row, col) for col in range(9)])

        for col in range(9):
            units.append([(row, col) for row in range(9)])

        for br in range(0, 9, 3):
            for bc in range(0, 9, 3):
                units.append([
                    (r, c)
                    for r in range(br, br + 3)
                    for c in range(bc, bc + 3)
                ])

        for unit in units:
            for number in range(1, 10):

                possible_cells = [
                    (r, c) for r, c in unit
                    if board[r][c] == 0
                    and number in candidates(r, c)
                ]

                if len(possible_cells) == 1:
                    r, c = possible_cells[0]
                    board[r][c] = number
                    techniques["Hidden Single"] += 1
                    steps.append(
                        f"Hidden Single: placed {number} at row {r + 1}, column {c + 1}"
                    )
                    progress = True
                    break

            if progress:
                break

        if progress:
            continue

        # Pointing Pairs
        for br in range(0, 9, 3):
            for bc in range(0, 9, 3):

                box_cells = [
                    (r, c)
                    for r in range(br, br + 3)
                    for c in range(bc, bc + 3)
                ]

                for number in range(1, 10):

                    possible_cells = [
                        (r, c) for r, c in box_cells
                        if board[r][c] == 0
                        and number in candidates(r, c)
                    ]

                    if len(possible_cells) < 2:
                        continue

                    same_row = len(set(r for r, c in possible_cells)) == 1
                    same_col = len(set(c for r, c in possible_cells)) == 1

                    targets = []

                    if same_row:
                        row = possible_cells[0][0]
                        targets = [
                            (row, c) for c in range(9)
                            if not (bc <= c < bc + 3)
                        ]

                    elif same_col:
                        col = possible_cells[0][1]
                        targets = [
                            (r, col) for r in range(9)
                            if not (br <= r < br + 3)
                        ]

                    for r, c in targets:

                        if board[r][c] == 0 and number in candidates(r, c):

                            eliminated.setdefault((r, c), set()).add(number)

                            techniques["Pointing Pair"] += 1
                            steps.append(
                                f"Pointing Pair: eliminated {number} "
                                f"from row {r + 1}, column {c + 1}"
                            )

                            progress = True
                            break

                    if progress:
                        break

                if progress:
                    break

            if progress:
                break

        if not progress:
            break

    solved = (
        all(0 not in row for row in board)
        and validate_board(board)
    )

    return {
        "solved": solved,
        "solution": board if solved else None,
        "steps": steps,
        "techniques_used": techniques,
        "execution_time": time.perf_counter() - start_time
    }
