
import time
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_advanced_logic(puzzle):

    start_time = time.perf_counter()

    board = [row[:] for row in puzzle]
    steps = []

    techniques_used = {
        "Naked Single": 0,
        "Hidden Single": 0,
        "Naked Pair": 0
    }

    if not validate_board(board):
        return {
            "solved": False,
            "solution": None,
            "steps": steps,
            "techniques_used": techniques_used,
            "execution_time": time.perf_counter() - start_time
        }

    eliminated = {}

    def candidates_for(row, col):
        key = (row, col)

        if key not in eliminated:
            eliminated[key] = set()

        return get_candidates(board, row, col) - eliminated[key]

    units = []

    for row in range(9):
        units.append([(row, col) for col in range(9)])

    for col in range(9):
        units.append([(row, col) for row in range(9)])

    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            units.append([
                (row, col)
                for row in range(box_row, box_row + 3)
                for col in range(box_col, box_col + 3)
            ])

    while True:

        progress = False

        # Naked Singles
        for row in range(9):
            for col in range(9):

                if board[row][col] == 0:

                    candidates = candidates_for(row, col)

                    if len(candidates) == 0:
                        return {
                            "solved": False,
                            "solution": None,
                            "steps": steps,
                            "techniques_used": techniques_used,
                            "execution_time": time.perf_counter() - start_time
                        }

                    if len(candidates) == 1:

                        number = next(iter(candidates))
                        board[row][col] = number

                        steps.append(
                            f"Naked Single: Placed {number} at row {row + 1}, column {col + 1}"
                        )

                        techniques_used["Naked Single"] += 1
                        progress = True
                        break

            if progress:
                break

        if progress:
            continue

        # Hidden Singles
        for unit in units:

            for number in range(1, 10):

                possible_cells = [
                    (row, col)
                    for row, col in unit
                    if board[row][col] == 0
                    and number in candidates_for(row, col)
                ]

                if len(possible_cells) == 1:

                    row, col = possible_cells[0]
                    board[row][col] = number

                    steps.append(
                        f"Hidden Single: Placed {number} at row {row + 1}, column {col + 1}"
                    )

                    techniques_used["Hidden Single"] += 1
                    progress = True
                    break

            if progress:
                break

        if progress:
            continue

        # Naked Pairs
        for unit in units:

            pairs = {}

            for row, col in unit:

                if board[row][col] == 0:

                    candidates = candidates_for(row, col)

                    if len(candidates) == 2:
                        pair = frozenset(candidates)
                        pairs.setdefault(pair, []).append((row, col))

            for pair, cells in pairs.items():

                if len(cells) == 2:

                    for row, col in unit:

                        if board[row][col] == 0 and (row, col) not in cells:

                            current = candidates_for(row, col)
                            new_candidates = current - pair

                            if new_candidates != current:

                                eliminated.setdefault((row, col), set()).update(pair)

                                steps.append(
                                    f"Naked Pair: Eliminated {sorted(pair)} "
                                    f"from row {row + 1}, column {col + 1}"
                                )

                                techniques_used["Naked Pair"] += 1
                                progress = True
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
        "techniques_used": techniques_used,
        "execution_time": time.perf_counter() - start_time
    }
