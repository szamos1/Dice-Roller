"""Module for the command-line interface and application entry point.

This module uses Click, allowing the user to launch either the command-line interface
or, using a flag, the graphical user interface.
"""

from tkinter import Tk

import click
from rich.console import Console
from rich.prompt import Prompt

from dice_roller.core.parsing import calculate_roll
from dice_roller.core.statistics import calculate_statistics
from dice_roller.gui import DiceRollerGUI
from dice_roller.ui.tables import create_rolls_table, create_stats_table


@click.command()
@click.option('--gui', is_flag=True, help='Start dice roller GUI')
def main(gui: bool):
    """Starts the application in either CLI or GUI mode.

    If the '--gui' flag is provided, it runs the Tkinter GUI.
    Otherwise, it runs a command-line loop that prompts the user for
    dice expressions, calculates the results and statistics of the rolls and then displays these
    in a formated Rich table. It exits when 'exit' is given as a response to a prompt.

    Args:
        gui (bool): Flag indicating whether to start the GUI app instead of the terminal application.
    """
    console = Console()
    if gui:
        console.print("[bold green]GUI is starting[/bold green]")
        root = Tk()
        DiceRollerGUI(root)
        root.mainloop()

    else:
        console.print("[bold green]Dice roller is starting[/bold green]\n"
                      "[light_green]Type [bold red]exit[/bold red] to quit the program[/light_green]")

        while True:
            exp = Prompt.ask(
                "Input the roll expression"
            )

            if exp == "exit":
                console.print("[bold red]Exiting[/bold red]")
                break

            else:
                try:
                    result = calculate_roll(exp)

                    roll_table = create_rolls_table(result)
                    console.print(roll_table)
                    console.print()

                    try:
                        stats = calculate_statistics(exp)

                        stats_table = create_stats_table(stats)
                        console.print(stats_table)

                    except Exception as e:
                        console.print(f"\t[bold red]Statistics could not be computed because: {e}[/bold red]")

                except Exception as e:
                    console.print(f"[bold red]{e}[/bold red]")


if __name__ == "__main__":
    main()