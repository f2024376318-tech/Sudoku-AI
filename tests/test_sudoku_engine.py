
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
