
import time
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_x_wing(puzzle):

    start_time = time.perf_counter()

    board = [row[:] for row in puzzle]

    techniques = {
        "Naked Single": 0,
        "Hidden Single": 0,
        "X-Wing": 0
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
        removed = eliminated.get((row, col), set())
        return get_candidates(board, row, col) - removed

    while True:

        progress = False

        # Naked Singles
        for r in range(9):
            for c in range(9):

                if board[r][c] == 0:

                    possible = candidates(r, c)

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
                        board[r][c] = number

                        techniques["Naked Single"] += 1

                        steps.append(
                            f"Naked Single: placed {number} at row {r + 1}, column {c + 1}"
                        )

                        progress = True
                        break

            if progress:
                break

        if progress:
            continue

        # Hidden Singles
        units = []

        for r in range(9):
            units.append([(r, c) for c in range(9)])

        for c in range(9):
            units.append([(r, c) for r in range(9)])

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
                    (r, c)
                    for r, c in unit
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

        # X-Wing technique
        for number in range(1, 10):

            # Check rows
            row_patterns = {}

            for r in range(9):

                columns = [
                    c for c in range(9)
                    if board[r][c] == 0
                    and number in candidates(r, c)
                ]

                if len(columns) == 2:
                    row_patterns[r] = tuple(columns)

            rows = list(row_patterns.keys())

            for i in range(len(rows)):

                for j in range(i + 1, len(rows)):

                    r1 = rows[i]
                    r2 = rows[j]

                    if row_patterns[r1] == row_patterns[r2]:

                        c1, c2 = row_patterns[r1]

                        targets = [
                            (r, c)
                            for r in range(9)
                            for c in (c1, c2)
                            if r not in (r1, r2)
                            and board[r][c] == 0
                            and number in candidates(r, c)
                        ]

                        if targets:

                            for r, c in targets:

                                eliminated.setdefault((r, c), set()).add(number)

                                techniques["X-Wing"] += 1

                                steps.append(
                                    f"X-Wing: eliminated {number} "
                                    f"from row {r + 1}, column {c + 1}"
                                )

                            progress = True
                            break

                if progress:
                    break

            if progress:
                break

            # Check columns
            column_patterns = {}

            for c in range(9):

                rows_with_candidate = [
                    r for r in range(9)
                    if board[r][c] == 0
                    and number in candidates(r, c)
                ]

                if len(rows_with_candidate) == 2:
                    column_patterns[c] = tuple(rows_with_candidate)

            columns = list(column_patterns.keys())

            for i in range(len(columns)):

                for j in range(i + 1, len(columns)):

                    c1 = columns[i]
                    c2 = columns[j]

                    if column_patterns[c1] == column_patterns[c2]:

                        r1, r2 = column_patterns[c1]

                        targets = [
                            (r, c)
                            for c in range(9)
                            for r in (r1, r2)
                            if c not in (c1, c2)
                            and board[r][c] == 0
                            and number in candidates(r, c)
                        ]

                        if targets:

                            for r, c in targets:

                                eliminated.setdefault((r, c), set()).add(number)

                                techniques["X-Wing"] += 1

                                steps.append(
                                    f"X-Wing: eliminated {number} "
                                    f"from row {r + 1}, column {c + 1}"
                                )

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
        "techniques_used": techniques,
        "execution_time": time.perf_counter() - start_time
    }
