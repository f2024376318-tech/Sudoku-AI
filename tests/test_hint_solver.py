
from algorithms.hint_solver import get_hint
from data.puzzles import PUZZLES
from data.advanced_puzzles import ADVANCED_PUZZLES


def test_hint_is_generated():

    result = get_hint(PUZZLES["Easy"])

    assert result["success"] is True
    assert result["hint"] is not None


def test_hint_contains_valid_position():

    result = get_hint(PUZZLES["Easy"])

    hint = result["hint"]

    assert 1 <= hint["row"] <= 9
    assert 1 <= hint["column"] <= 9
    assert 1 <= hint["number"] <= 9


def test_hint_is_for_an_empty_cell():

    puzzle = [row[:] for row in PUZZLES["Easy"]]

    result = get_hint(puzzle)

    hint = result["hint"]

    assert puzzle[hint["row"] - 1][hint["column"] - 1] == 0


def test_invalid_puzzle_has_no_hint():

    result = get_hint(ADVANCED_PUZZLES["Invalid"])

    assert result["success"] is False
    assert result["hint"] is None


def test_original_puzzle_is_not_modified():

    puzzle = [row[:] for row in PUZZLES["Easy"]]

    get_hint(puzzle)

    assert puzzle == PUZZLES["Easy"]
