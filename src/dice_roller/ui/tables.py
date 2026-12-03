"""Module fot generating formated terminal tables for dice roll outputs.

This module uses the Rich library to generate visually appealing terminal tables
for displaying dice roll results and statistics.
"""

from rich import box
from rich.table import Table

from dice_roller.core.statistics import Statistics

def create_rolls_table(results: list) -> Table:
    """Creates a formatted terminal table for displaying individual dice roll results.

    Args:
        results (list): List of integer values representing the individual dice roll results.

    Returns:
        Table: A Rich table object filled with indexed results,
            formatted with alternating row colors.
    """
    table = Table(
        title="[bold yellow]Roll Results[/bold yellow]",
        box=box.ROUNDED,
        header_style="on blue",
        border_style="white",
        title_justify="left",
        expand=False,
    )

    table.add_column("#", justify="right", width=4)
    table.add_column("Result", style="bold bright_green", justify="center", min_width=10)

    for i, res in enumerate(results, 1):
        style = "on #1e1e2e" if i % 2 == 0 else ""
        table.add_row(f"{i}.", f"{res}", style=style)

    return table

def create_stats_table(stats: Statistics) -> Table:
    """Creates a formatted terminal table for displaying dice roll statistics.

    Args:
        stats (Statistics): A dataclass containing the calculated minimum,
            maximum and average values of a dice roll expression.

    Returns:
        Table: A Rich table object displaying the bounds and expected value
            of a dice roll expression.
    """
    table = Table(
        title="[bold yellow]Roll Statistics[/bold yellow]",
        box=box.ROUNDED,
        border_style="white",
        title_justify="left",
        show_header=False,
    )

    table.add_column(style="bold white", justify="left")
    table.add_column(style="bold green", justify="right")

    table.add_row("Minimum Roll", str(stats.min))
    table.add_row("Maximum Roll", str(stats.max))
    table.add_row("Average Roll", str(stats.avg))

    return table


