import pytest

from dice_roller.core.statistics import Statistics, calculate_statistics


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1d6", Statistics(min=1, max=6, avg=3.5)),
        ("3d8+2", Statistics(min=5, max=26, avg=15.5)),
        ("2*4d10+1", Statistics(min=5, max=41, avg=23)),
    ],
)
def test_calculate_statistics_for_regular_inputs(expression, expected):
    assert calculate_statistics(expression) == expected


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2d6-3", Statistics(min=-1, max=9, avg=4)),
        ("3d8-20", Statistics(min=-17, max=4, avg=-6.5)),
        ("5d4-1", Statistics(min=4, max=19, avg=11.5)),
    ],
)
def test_calculate_statistics_with_negative_bonus(expression, expected):
    assert calculate_statistics(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "invalid",
        "d6",
        "2d3",
        "0d6",
        "101d6",
        "10001*1d6",
        "1d6++2",
    ],
)
def test_calculate_statistics_raises_value_error_for_invalid_inputs(expression):
    with pytest.raises(ValueError):
        calculate_statistics(expression)
