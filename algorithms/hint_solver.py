
from algorithms.sudoku_engine import validate_board
from algorithms.mrv_solver import solve_mrv


def get_hint(puzzle):

    if not validate_board(puzzle):
        return {
            "success": False,
            "message": "Invalid Sudoku puzzle.",
            "hint": None
        }

    result = solve_mrv(puzzle)

    if not result["solved"]:
        return {
            "success": False,
            "message": "No solution could be found.",
            "hint": None
        }

    solution = result["solution"]

    for row in range(9):
        for col in range(9):

            if puzzle[row][col] == 0:

                return {
                    "success": True,
                    "message": "Hint found successfully!",
                    "hint": {
                        "row": row + 1,
                        "column": col + 1,
                        "number": solution[row][col]
                    }
                }

    return {
        "success": False,
        "message": "The puzzle is already complete.",
        "hint": None
    }
