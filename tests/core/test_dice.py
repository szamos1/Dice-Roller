from unittest.mock import patch
import pytest

from dice_roller.core.dice import roll_die


@patch("dice_roller.core.dice.random.randint", side_effect=[1, 4, 6])
def test_roll_die_sums_regular_inputs(mock_randint):
    assert roll_die(8, 3, 2) == 13
    assert mock_randint.call_count == 3


@patch("dice_roller.core.dice.random.randint", side_effect=[5, 2])
def test_roll_die_sums_with_negative_bonus(mock_randint):
    assert roll_die(6, 2, -3) == 4
    assert mock_randint.call_count == 2


@pytest.mark.parametrize("count", [0, -1, -5])
def test_roll_die_returns_zero_when_count_is_not_positive(count):
    assert roll_die(20, count, 7) == 0


def test_single_die_rolls_stay_within_face_value_range():
    face_value = 20

    for _ in range(1000):
        result = roll_die(face_value, 1, 0)
        assert 1 <= result <= face_value
