
from algorithms.sudoku_engine import (
    validate_board,
    find_empty,
    get_candidates,
    is_complete
)

from data.puzzles import PUZZLES


def test_valid_puzzle():
    assert validate_board(PUZZLES["Easy"]) is True


def test_invalid_puzzle():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[0][1] = 5

    assert validate_board(board) is False


def test_find_empty():
    result = find_empty(PUZZLES["Easy"])

    assert result is not None


def test_get_candidates():
    board = [row[:] for row in PUZZLES["Easy"]]

    candidates = get_candidates(board, 0, 2)

    assert candidates == {1, 2, 4}


def test_incomplete_puzzle():
    assert is_complete(PUZZLES["Easy"]) is False


def test_solved_board_is_complete():
    solved_board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]

    assert is_complete(solved_board) is True


def test_board_with_duplicate_in_box_is_invalid():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[0][0] = 5
    board[1][1] = 5

    assert validate_board(board) is False


def test_full_but_invalid_board_is_not_complete():
    board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 5]
    ]

    assert is_complete(board) is False


def test_find_empty_returns_none_for_full_board():
    solved_board = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9]
    ]

    assert find_empty(solved_board) is None


def test_boolean_values_are_rejected():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[0][0] = True

    assert validate_board(board) is False


def test_board_with_fewer_than_nine_rows_is_rejected():
    board = [row[:] for row in PUZZLES["Easy"][:-1]]

    assert validate_board(board) is False


def test_board_with_short_row_is_rejected():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[0] = board[0][:-1]

    assert validate_board(board) is False


def test_filled_cell_has_no_candidates():
    board = [row[:] for row in PUZZLES["Easy"]]

    candidates = get_candidates(board, 0, 0)

    assert candidates == set()


def test_board_with_duplicate_in_row_is_invalid():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[0][2] = board[0][0]

    assert validate_board(board) is False


def test_board_with_duplicate_in_column_is_invalid():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[1][0] = board[0][0]

    assert validate_board(board) is False


def test_board_with_duplicate_in_same_box_is_invalid():
    board = [row[:] for row in PUZZLES["Easy"]]
    board[1][1] = board[0][0]

    assert validate_board(board) is False
