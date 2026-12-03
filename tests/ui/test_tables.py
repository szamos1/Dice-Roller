import pytest

from dice_roller.core.statistics import Statistics
from dice_roller.ui.tables import create_rolls_table, create_stats_table


def test_create_rolls_table_has_two_columns_and_one_row_per_result():
    table = create_rolls_table([1, 6, 3])

    assert len(table.columns) == 2
    assert table.row_count == 3
    assert table.columns[0]._cells == ["1.", "2.", "3."]
    assert table.columns[1]._cells == ["1", "6", "3"]


def test_create_rolls_table_handles_empty_results():
    table = create_rolls_table([])

    assert len(table.columns) == 2
    assert table.row_count == 0


@pytest.mark.parametrize(
    "results",
    [
        [4],
        [1, 2, 3, 4, 5],
        [-2, 0, 7],
    ],
)
def test_create_rolls_table_result_count_matches_input(results):
    table = create_rolls_table(results)

    assert table.row_count == len(results)


def test_create_rolls_table_has_expected_headers_and_title():
    table = create_rolls_table([5])

    assert table.title == "[bold yellow]Roll Results[/bold yellow]"
    assert table.show_header is True
    assert [column.header for column in table.columns] == ["#", "Result"]


def test_create_stats_table_has_two_columns_and_three_rows():
    table = create_stats_table(Statistics(min=-1, max=9, avg=4))

    assert len(table.columns) == 2
    assert table.row_count == 3


def test_create_stats_table_displays_statistics_content():
    table = create_stats_table(Statistics(min=2, max=12, avg=7))

    assert table.columns[0]._cells == ["Minimum Roll", "Maximum Roll", "Average Roll"]
    assert table.columns[1]._cells == ["2", "12", "7"]


@pytest.mark.parametrize(
    ("stats", "expected"),
    [
        (Statistics(min=1, max=6, avg=3.5), ["1", "6", "3.5"]),
        (Statistics(min=-5, max=0, avg=-2.5), ["-5", "0", "-2.5"]),
    ],
)
def test_create_stats_table_formats_all_stat_values(stats, expected):
    table = create_stats_table(stats)

    assert table.columns[1]._cells == expected


def test_create_stats_table_has_expected_title_and_hidden_header():
    table = create_stats_table(Statistics(min=1, max=6, avg=3.5))

    assert table.title == "[bold yellow]Roll Statistics[/bold yellow]"
    assert table.show_header is False