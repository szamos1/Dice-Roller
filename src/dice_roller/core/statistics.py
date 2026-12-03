"""Module for computing the statistical properties of a dice roll expression.

This module determines the minimum, maximum and average values
belonging to a dice roll expression, without rolling the dice.
"""

from dice_roller.core.parsing import parse_expression
from dataclasses import dataclass

@dataclass
class Statistics:
    """Represents the statistical properties if a dice roll.

    Attributes:
        min (int): The absolute possible minimum result of a dice roll.
        max (int): The absolute possible maximum result of a dice roll.
        avg (float): The expected average result of the roll.
    """
    min: int
    max: int
    avg: float


def calculate_statistics(exp: str) -> Statistics:
    """Calculates the statistical properties of a dice roll expression.
    Args:
        exp (str): The dice role string expression (e.g., '3*6d6-3'). Keep in mind
            that roll repetitions (e.g., '5*') don't alter the statistics of the actual roll.

    Returns:
        Statistics: A dataclass containing the calculated minimum, maximum and average values.

    Raises:
        ValueError: If the dice roll string expression is invalid.
    """
    try:
        parsed = parse_expression(exp)
        min = parsed.die_count + parsed.bonus
        max = parsed.die_count * parsed.face_value + parsed.bonus
        avg = parsed.die_count * (parsed.face_value / 2 + 0.5) + parsed.bonus
        return Statistics(min=min, max=max, avg=avg)
    except ValueError as e:
        raise e