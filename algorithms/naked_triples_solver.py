
import time
from itertools import combinations
from algorithms.sudoku_engine import validate_board, get_candidates


def solve_naked_triples(puzzle):

    start_time = time.perf_counter()
    board = [row[:] for row in puzzle]
    eliminated = {}
    steps = []

    techniques = {
        "Naked Single": 0,
        "Hidden Single": 0,
        "Naked Triple": 0
    }

    if not validate_board(board):
        return {
            "solved": False,
            "solution": None,
            "steps": steps,
            "techniques_used": techniques,
            "execution_time": time.perf_counter() - start_time
        }

    def candidates(r, c):
        return get_candidates(board, r, c) - eliminated.get((r, c), set())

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
                        steps.append(f"Naked Single: placed {number} at row {r + 1}, column {c + 1}")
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
                    (r, c) for r, c in unit
                    if board[r][c] == 0 and number in candidates(r, c)
                ]

                if len(possible_cells) == 1:
                    r, c = possible_cells[0]
                    board[r][c] = number
                    techniques["Hidden Single"] += 1
                    steps.append(f"Hidden Single: placed {number} at row {r + 1}, column {c + 1}")
                    progress = True
                    break

            if progress:
                break

        if progress:
            continue

        # Naked Triples
        for unit in units:

            empty_cells = [
                (r, c) for r, c in unit
                if board[r][c] == 0 and 2 <= len(candidates(r, c)) <= 3
            ]

            for group in combinations(empty_cells, 3):

                combined = set()

                for r, c in group:
                    combined.update(candidates(r, c))

                if len(combined) != 3:
                    continue

                group_set = set(group)

                for r, c in unit:

                    if (r, c) not in group_set and board[r][c] == 0:

                        removable = candidates(r, c) & combined

                        if removable:
                            eliminated.setdefault((r, c), set()).update(removable)

                            techniques["Naked Triple"] += len(removable)

                            steps.append(
                                f"Naked Triple: eliminated {sorted(removable)} "
                                f"from row {r + 1}, column {c + 1}"
                            )

                            progress = True

                if progress:
                    break

            if progress:
                break

        if not progress:
            break

    solved = all(0 not in row for row in board) and validate_board(board)

    return {
        "solved": solved,
        "solution": board if solved else None,
        "steps": steps,
        "techniques_used": techniques,
        "execution_time": time.perf_counter() - start_time
    }
