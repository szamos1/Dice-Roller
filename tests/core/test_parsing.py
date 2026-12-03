from unittest.mock import call, patch
import pytest

from dice_roller.core.parsing import (
    DIE_FACE_VALUES,
    MAX_DICE_ROLLED,
    MAX_ROLL_REPETITIONS,
    Expression,
    calculate_roll,
    parse_expression,
)


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1d6", Expression(1, 1, 6, 0)),
        ("1d6+0", Expression(1, 1, 6, 0)),
        ("3d20+5", Expression(1, 3, 20, 5)),
        ("2d8-4", Expression(1, 2, 8, -4)),
        ("4*6d4+1", Expression(4, 6, 4, 1)),
        ("2*1d100", Expression(2, 1, 100, 0)),
        (
            f"{MAX_ROLL_REPETITIONS}*{MAX_DICE_ROLLED}d{DIE_FACE_VALUES[-1]}-0",
            Expression(MAX_ROLL_REPETITIONS, MAX_DICE_ROLLED, DIE_FACE_VALUES[-1], 0),
        ),
    ],
)
def test_parse_expression_accepts_valid_expressions(expression, expected):
    assert parse_expression(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "1",
        "d",
        "d6",
        "1d",
        "1d6+",
        "1d6-",
        "1d6*2",
        "1d6++2",
        "1d6+-2",
        "1D6",
        "1 d6",
        "1d6\n",
        "1*2*3d6",
        "1d6+2extra",
        "1d6.0",
    ],
)
def test_parse_expression_rejects_invalid_formats(expression):
    with pytest.raises(ValueError):
        parse_expression(expression)


@pytest.mark.parametrize(
    "expression",
    [
        "0d6",
        "1d0",
        "1d3",
        "101d6",
        "10001*1d6",
        "0*1d6",
    ],
)
def test_parse_expression_rejects_invalid_values(expression):
    with pytest.raises(ValueError):
        parse_expression(expression)


@patch("dice_roller.core.parsing.dice.roll_die", side_effect=[11, 12])
def test_calculate_roll_returns_each_repeated_roll(mock_roll_die):
    assert calculate_roll("2*3d6+4") == [11, 12]
    assert mock_roll_die.call_args_list == [call(6, 3, 4), call(6, 3, 4)]


@patch("dice_roller.core.parsing.dice.roll_die", return_value=7)
def test_calculate_roll_returns_single_roll_for_expression_without_repetitions(mock_roll_die):
    assert calculate_roll("2d8-1") == [7]
    mock_roll_die.assert_called_once_with(8, 2, -1)


@pytest.mark.parametrize("expression", ["not a roll", "1d3", "0*1d6"])
def test_calculate_roll_raises_value_error_for_invalid_expressions(expression):
    with pytest.raises(ValueError):
        calculate_roll(expression)
