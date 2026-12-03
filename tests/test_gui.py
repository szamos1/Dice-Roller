from unittest.mock import patch

import pytest

from dice_roller import gui
from dice_roller.core.statistics import Statistics


@pytest.fixture
def app():
    root = gui.tk.Tk()
    root.withdraw()
    app = gui.DiceRollerGUI(root)
    yield app
    root.destroy()


def test_initialization_sets_defaults(app):
    assert app.times_rolled_var.get() == 1
    assert app.dice_rolled_var.get() == 1
    assert app.sides_var.get() == 6
    assert app.bonus_var.get() == 0

    assert app.root.title() == "Dice Roller"
    assert app.root.resizable() == (0, 0)
    assert app.main_frame.winfo_exists()
    assert app.result_listbox.winfo_exists()
    assert app.canvas_widget.winfo_exists()
    assert app.ax.axison
    assert app.ax.title.get_text() == "Distribution of Dice Roll Results"
    assert app.ax.xaxis.label.get_text() == ""
    assert app.ax.yaxis.label.get_text() == "Frequency of Result"
    assert app.ax.title.get_fontsize() == 11
    assert app.ax.yaxis.label.get_fontsize() == 9
    assert app.ax.get_xticklabels()[0].get_fontsize() == 8


def test_set_sides_value_updates_sides_variable(app):
    app._set_sides_value(20)

    assert app.sides_var.get() == 20


@patch("dice_roller.gui.calculate_statistics", return_value=Statistics(2, 9, 5.5))
@patch("dice_roller.gui.calculate_roll", return_value=[4, 9, 3])
def test_on_roll_updates_results_statistics_and_chart(
    mock_roll, mock_statistics, app
):
    app.times_rolled_var.set(3)
    app.dice_rolled_var.set(2)
    app.sides_var.set(8)
    app.bonus_var.set(-1)

    app._on_roll()

    mock_roll.assert_called_once_with("3*2d8-1")
    mock_statistics.assert_called_once_with("3*2d8-1")
    assert app.result_listbox.get(0, gui.tk.END) == (
        "1.\t\t4",
        "2.\t\t9",
        "3.\t\t3",
    )
    assert app.min_label.cget("text") == "Min Value: 2"
    assert app.max_label.cget("text") == "Max Value: 9"
    assert app.avg_label.cget("text") == "Avg Value: 5.5"
    assert len(app.ax.patches) == 8
    assert list(app.ax.get_xticks()) == list(range(2, 10))
    assert app.ax.axison
    assert app.ax.title.get_text() == "Distribution of Dice Roll Results"
    assert app.ax.xaxis.label.get_text() == ""
    assert app.ax.yaxis.label.get_text() == "Frequency of Result"
    assert app.ax.title.get_fontsize() == 11
    assert app.ax.yaxis.label.get_fontsize() == 9
    assert app.ax.get_xticklabels()[0].get_fontsize() == 8


@patch("dice_roller.gui.calculate_statistics", return_value=Statistics(1, 6, 3.5))
@patch("dice_roller.gui.calculate_roll", return_value=[1] * 100)
def test_on_roll_formats_results_across_99_100_boundary(
    mock_roll, _mock_statistics, app
):
    app.times_rolled_var.set(100)
    app.dice_rolled_var.set(1)
    app.sides_var.set(6)
    app.bonus_var.set(0)

    app._on_roll()

    mock_roll.assert_called_once_with("100*1d6+0")
    assert app.result_listbox.size() == 100
    assert app.result_listbox.get(98) == "99.\t\t1"
    assert app.result_listbox.get(99) == "100.\t1"


@patch("dice_roller.gui.messagebox.showwarning")
@patch("dice_roller.gui.calculate_roll", side_effect=ValueError("Invalid expression"))
def test_on_roll_shows_warning_for_invalid_expression(
    _mock_roll, showwarning, app
):
    app.times_rolled_var.set(0)
    app.dice_rolled_var.set(1)
    app.sides_var.set(6)
    app.bonus_var.set(0)

    app._on_roll()

    showwarning.assert_called_once_with("Warning", "Invalid expression")
    assert app.result_listbox.size() == 0


@patch("dice_roller.gui.messagebox.showwarning")
def test_on_roll_shows_input_warning_for_tk_error(showwarning, app):
    app.times_rolled_var.set("not an integer")

    app._on_roll()

    showwarning.assert_called_once()
    title, message = showwarning.call_args.args
    assert title == "Warning"
    assert message.startswith("Incorrect use of input field(s):")
    assert "not an integer" in message


@patch("dice_roller.gui.messagebox.showwarning")
@patch("dice_roller.gui.calculate_statistics", side_effect=ValueError("Statistics failed"))
@patch("dice_roller.gui.calculate_roll", return_value=[5])
def test_on_roll_shows_warning_when_statistics_calculation_fails(
    _mock_roll, _mock_statistics, showwarning, app
):
    app.times_rolled_var.set(1)
    app.dice_rolled_var.set(1)
    app.sides_var.set(6)
    app.bonus_var.set(0)

    app._on_roll()

    showwarning.assert_called_once_with("Warning", "Statistics failed")
    assert app.result_listbox.get(0) == "1.\t\t5"


def test_toggle_canvas_shows_then_hides_graph(app):
    assert tuple(app.fig.get_size_inches()) == pytest.approx((16 / 3, 8 / 3), abs=0.01)

    app._toggle_canvas()

    assert app.canvas_shown is True
    assert app.canvas_widget.grid_info()["column"] == 0
    assert app.canvas_widget.grid_info()["row"] == 0
    assert app.canvas_toggle_button.cget("text") == "Toggle Graph (Shown)"

    app._toggle_canvas()

    assert app.canvas_shown is False
    assert app.canvas_widget.winfo_manager() == ""
    assert app.canvas_toggle_button.cget("text") == "Toggle Graph (Hidden)"