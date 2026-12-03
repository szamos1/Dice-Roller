from unittest.mock import patch
from click.testing import CliRunner

from dice_roller import cli
from dice_roller.core.statistics import Statistics


def test_exit_prompt_prints_exit_message_and_stops():
    result = CliRunner().invoke(cli.main, input="exit\n")

    assert result.exit_code == 0
    assert "Exiting" in result.output
    assert result.output.count("Input the roll expression") == 1


@patch("dice_roller.cli.calculate_roll", return_value=[10])
@patch(
    "dice_roller.cli.calculate_statistics",
    return_value=Statistics(min=1, max=20, avg=10.5),
)
def test_valid_roll_prompt_is_processed(mock_stats, mock_roll):
    result = CliRunner().invoke(cli.main, input="1d20\nexit\n")

    assert result.exit_code == 0
    mock_roll.assert_called_once_with("1d20")
    mock_stats.assert_called_once_with("1d20")


def test_intro_text_is_printed():
    result = CliRunner().invoke(cli.main, input="exit\n")

    assert "Dice roller is starting" in result.output
    assert "Type exit to quit the program" in result.output


@patch("dice_roller.cli.DiceRollerGUI")
@patch("dice_roller.cli.Tk")
def test_gui_flag_starts_gui_and_enters_mainloop(tk, gui):
    root = tk.return_value
    result = CliRunner().invoke(cli.main, ["--gui"])

    assert result.exit_code == 0
    assert "GUI is starting" in result.output
    tk.assert_called_once_with()
    gui.assert_called_once_with(root)
    root.mainloop.assert_called_once_with()


def test_invalid_roll_prints_error_message():
    result = CliRunner().invoke(cli.main, input="invalid\nexit\n")

    assert result.exit_code == 0
    assert "Invalid expression" in result.output
    assert "Exiting" in result.output