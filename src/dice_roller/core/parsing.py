"""Module for parsing and evaluating dice roll expressions

This module validates formatted dice strings (e.g., '3*5d6-4') using regular expressions,
then parses them into a dataclass and uses a dice-roller core to generate randomized results.
"""

from dataclasses import dataclass
import re
from dice_roller.core import dice

MAX_ROLL_REPETITIONS = 10000
MAX_DICE_ROLLED = 100
DIE_FACE_VALUES = [4, 6, 8, 10, 12, 20, 100]

PATTERN_MAX = r'\d+\*\d+d\d{1,3}[-+]\d+'
PATTERN_BONUS = r'\d+d\d{1,3}[-+]\d+'
PATTERN_REPETITION = r'\d+\*\d+d\d{1,3}'
PATTERN_MIN = r'\d+d\d{1,3}'


@dataclass
class Expression:
    """Represents a parsed dice roll expression.

    Attributes:
        times_rolled (int): The number of times the roll is repeated.
        die_count (int): The number of dice rolled for each roll.
        face_value (int): The number faces on each die being rolled.
        bonus (int): Integer modifier added to or subtracted from each roll.
    """
    times_rolled: int
    die_count: int
    face_value: int
    bonus: int

def parse_expression(exp: str) -> Expression:
    """Parses a dice roll expression into its components.

    Args:
        exp (str): The dice string to be parsed (e.g., '4*6d4+1').

    Returns:
        Expression: A dataclass containing the times rolled, die count, face value and bonus modifier.

    Raises:
        ValueError: If the expression format is invalid, if times_rolled or die_count is equal to 0,
            if times_rolled or die_count exceeds the maximum limitations
            or if the face_value is not one of the supported face values.
    """
    times_rolled = 1

    if re.fullmatch(PATTERN_MAX, exp) or re.fullmatch(PATTERN_REPETITION, exp):
        times_rolled = int(exp.split('*', 1)[0])
        exp = exp.split('*', 1)[1]
    elif re.fullmatch(PATTERN_BONUS, exp) is None and re.fullmatch(PATTERN_MIN, exp) is None:
        raise ValueError("Invalid expression")


    die_count = int(exp.split('d', 1)[0])
    exp = exp.split('d', 1)[1]

    face_value = ""
    bonus = ""

    switch = True
    for i in exp:
        if i.isdigit():
            if switch:
                face_value = face_value+i
            else:
                bonus = bonus+i
        else:
            bonus = bonus + i
            switch = False

    face_value = int(face_value)
    if bonus != "":
        if bonus[0] != '-' and bonus[0] != '+':
            raise ValueError("Invalid expression at bonus sign")
        else: bonus = int(bonus)
    else: bonus = 0

    if times_rolled == 0 or die_count == 0:
        raise ValueError("Invalid expression")
    if times_rolled > MAX_ROLL_REPETITIONS:
        raise ValueError("Too many roll repetitions")
    if die_count > MAX_DICE_ROLLED:
        raise ValueError("Too many dice rolled")

    if face_value not in DIE_FACE_VALUES:
        raise ValueError("Invalid face value")

    return Expression(times_rolled, die_count, face_value, bonus)

def calculate_roll(exp: str):
    """Calculates the results of a dice roll expression.

    Args:
        exp (str): The dice string to be parsed (e.g., '4*6d4+1').

    Returns:
        list: A list containing integers, where each integer is
            the result of a single roll sequence.

    Raises:
        ValueError: If the provided expression cannot be parsed.
    """
    try:
        parsed = parse_expression(exp)
        result = []
        for i in range(0, parsed.times_rolled):
            result.append(dice.roll_die(parsed.face_value, parsed.die_count, parsed.bonus))

        return result
    except ValueError as e:
        raise e