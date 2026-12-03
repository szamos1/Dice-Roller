"""Module for base dice rolling

This module provides the base dice rolling and randomization mechanics the other
modules use.
"""
import random

def roll_die(face_value: int, count: int, bonus: int) -> int:
    """Rolls one or more dice of a single type and modifies the result with the bonus

    Args:
        face_value (int): The number of faces on the die (e.g., 20 for a d20)
        count (int): The number of dice to roll
        bonus (int): Modifier to be added or subtracted once all the dice are rolled

    Returns:
        int: The sum of the rolled dice plus or minus the bonus
    """
    result = 0
    if count > 0:
        for i in range(0, count):
            result += random.randint(1, face_value)
        return result + bonus
    return result