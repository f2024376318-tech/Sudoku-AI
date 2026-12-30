
from algorithms.backtracking_solver import solve_backtracking
from algorithms.mrv_solver import solve_mrv
from algorithms.logic_solver import solve_logic
from algorithms.advanced_logic_solver import solve_advanced_logic
from algorithms.pointing_pair_solver import solve_pointing_pairs
from algorithms.x_wing_solver import solve_x_wing
from algorithms.naked_triples_solver import solve_naked_triples
from algorithms.csp_heuristics_solver import solve_csp_heuristics

from algorithms.sudoku_engine import is_complete
from data.puzzles import PUZZLES


SOLVERS = [
    solve_backtracking,
    solve_mrv,
    solve_logic,
    solve_advanced_logic,
    solve_pointing_pairs,
    solve_x_wing,
    solve_naked_triples,
    solve_csp_heuristics
]


def test_search_algorithms_solve_easy_puzzle():

    for solver in [solve_backtracking, solve_mrv, solve_csp_heuristics]:

        result = solver(PUZZLES["Easy"])

        assert result["solved"] is True
        assert is_complete(result["solution"])


def test_logic_algorithms_solve_easy_puzzle():

    for solver in SOLVERS[2:7]:

        result = solver(PUZZLES["Easy"])

        assert result["solved"] is True
        assert is_complete(result["solution"])


def test_mrv_solves_hard_puzzle():

    result = solve_mrv(PUZZLES["Hard"])

    assert result["solved"] is True
    assert is_complete(result["solution"])


def test_solvers_do_not_modify_original_puzzle():

    puzzle = [row[:] for row in PUZZLES["Easy"]]

    solve_mrv(puzzle)

    assert puzzle == PUZZLES["Easy"]


def test_solvers_preserve_original_numbers():
    for solver in SOLVERS:
        puzzle = [row[:] for row in PUZZLES["Easy"]]
        result = solver(puzzle)

        if result["solved"]:
            solution = result["solution"]

            for row in range(9):
                for col in range(9):
                    if puzzle[row][col] != 0:
                        assert solution[row][col] == puzzle[row][col]

from algorithms.sudoku_engine import validate_board


def test_all_solvers_return_valid_solutions_for_easy_puzzle():
    for solver in SOLVERS:
        result = solver(PUZZLES["Easy"])

        assert result["solved"] is True
        assert validate_board(result["solution"]) is True
        assert is_complete(result["solution"]) is True
