"""Module for the graphical user interface for the Dice Roller app.

This module uses Tkinter to create a desktop GUI for inputting dice roll
expressions, reading results from a scrollable display and displaying calculated statistics as well as
Matplotlib charts.
"""

import tkinter as tk
from tkinter import ttk, messagebox

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from dice_roller.core.parsing import calculate_roll
from dice_roller.core.statistics import calculate_statistics


class DiceRollerGUI:
    """Graphical user interface for the Dice Roller app.

    This class manages the layout of the GUI, user inputs, event handling
    and data visualization for the Dice Roller using Tkinter and Matplotlib.

    Attributes:
        root (tk.Tk): The root Tkinter window.
        style (ttk.Style): Styling for the widgets.
        main_frame (ttk.Frame): The main container for the widgets.
        times_rolled_var (ttk.IntVar): Tracks the number of roll repetitions.
        dice_rolled_var (ttk.IntVar): Tracks the number of dice rolled.
        sides_var (ttk.IntVar): Tracks the sides of the dice rolled.
        bonus_var (ttk.IntVar): Tracks the bonus modifying the result of each roll.
    """
    def __init__(self, root: tk.Tk):
        """Initializes the GUI components and builds the interface.

        Args:
            root (tk.Tk): The root Tkinter window.
        """
        self.root = root
        self.root.title("Dice Roller")
        self.root.geometry("")
        self.root.resizable(False, False)
        self.root.focus_force()

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.main_frame = ttk.Frame(self.root, padding="3 3 12 12")
        self.main_frame.grid(column=0, row=0, sticky="nsew")

        self.times_rolled_var = tk.IntVar(value=1)
        self.dice_rolled_var = tk.IntVar(value=1)
        self.sides_var = tk.IntVar(value=6)
        self.bonus_var = tk.IntVar(value=0)

        self._create_sides_buttons()
        self._create_input_section()
        self._create_roll_button()
        self._create_result_display()
        self._create_statistics()
        self._create_quit_button()

    def _create_header(self):
        """Creates the header for the application."""
        header_label = ttk.Label(self.main_frame,
                                text="Dice Roller",
                                font=("Helvetica", 18, "bold"),
                                anchor="center")
        header_label.grid(column=0, row=0, sticky="nsew")

    def _create_sides_buttons(self):
        """Creates the buttons that set the face value of the dice rolled."""
        dice_sides_frame = ttk.LabelFrame(self.main_frame, text="Dice", padding="5")
        dice_sides_frame.grid(column=1, row=1, sticky="nsew")

        presets = [("d4", 4), ("d6", 6), ("d8", 8), ("d10", 10), ("d12", 12), ("d20", 20), ("d100", 100)]

        for i, (text, value) in enumerate(presets):
            btn = ttk.Button(dice_sides_frame,
                             text=text,
                             width=5,
                             padding="3",
                             command=lambda s=value: self._set_sides_value(s))
            btn.grid(column=i, row=0, sticky="nsew")

    def _create_input_section(self):
        """Creates the input spinboxes for times rolled, number of dice rolled, and bonus."""
        input_frame = ttk.LabelFrame(self.main_frame, text="Input Section", padding="3 3 12 12")
        input_frame.grid(column=1, row=2, sticky="nsew")

        input_frame.grid_columnconfigure(0, weight=1)
        input_frame.grid_columnconfigure(1, weight=1)

        ttk.Label(input_frame, text="Times Rolled").grid(column=0, row=2, sticky="w", pady=5)

        times_rolled_spinbox = ttk.Spinbox(
            input_frame, from_=1, to=10000, textvariable=self.times_rolled_var, width=10,)
        times_rolled_spinbox.grid(column=1, row=2, sticky="e", pady=5)

        ttk.Label(input_frame, text="Number of Dice Rolled").grid(column=0, row=3, sticky="w", pady=5)

        dice_rolled_spinbox = ttk.Spinbox(
            input_frame, from_=1, to=100, textvariable=self.dice_rolled_var, width=10,)
        dice_rolled_spinbox.grid(column=1, row=3, sticky="e", pady=5)

        ttk.Label(input_frame, text="Bonus (+/-)").grid(column=0, row=4, sticky="w", pady=5)

        bonus_spinbox = ttk.Spinbox(
            input_frame, from_=-100, to=100, textvariable=self.bonus_var, width=10,)
        bonus_spinbox.grid(column=1, row=4, sticky="e", pady=5)

    def _create_roll_button(self):
        """Creates the main button that triggers the dice roll."""
        self.style.configure(
            "Accent.TButton", font=("Helvetica", 11, "bold"), padding=6
        )

        roll_button = ttk.Button(self.main_frame,
                                 text="Roll",
                                 style="Accent.TButton",
                                 command=self._on_roll)
        roll_button.grid(column=1, row=5, sticky="nsew")

    def _create_result_display(self):
        """Creates the listbox with a scrollbar that displays the results of the rolls."""
        result_frame = ttk.LabelFrame(self.main_frame, text="Result", padding="5")
        result_frame.grid(column=0, row=0, sticky="nsew", rowspan=6)

        result_frame.grid_columnconfigure(0, weight=1)

        self.result_listbox = tk.Listbox(result_frame,
                                    height=5,
                                    bd=0,
                                    highlightthickness=0,
                                    font="TkFixedFont")
        scrollbar = ttk.Scrollbar(result_frame,
                                  orient="vertical",
                                  command=self.result_listbox.yview
                                  )
        self.result_listbox.config(yscrollcommand=scrollbar.set)

        self.result_listbox.pack(side="left", fill="y", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _create_statistics(self):
        """Creates the labels displaying the statistics and the toggleable Matplotlib graph."""
        statistics_frame = ttk.LabelFrame(self.main_frame, text="Statistics", padding="5")
        statistics_frame.grid(column=0, row=6, sticky="nsew", columnspan=2)

        for i in range(3):
            statistics_frame.grid_columnconfigure(i, weight=1)

        self.fig, self.ax = plt.subplots(figsize=(16 / 3, 8 / 3), dpi=100)

        self.ax.hist([], bins= 1, rwidth=0.8, color='#4A90E2', edgecolor='black')
        self.ax.set_facecolor("#dcdad6")
        self._configure_chart_text()
        self.ax.set_xticks(range(1))

        self.canvas = FigureCanvasTkAgg(self.fig, master=statistics_frame)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_shown = False

        self.min_label = ttk.Label(statistics_frame, text="Min Value: -", anchor="center")
        self.min_label.grid(column=0, row=1, sticky="nsew", pady=5)

        self.max_label = ttk.Label(statistics_frame, text="Max Value: -", anchor="center")
        self.max_label.grid(column=1, row=1, sticky="nsew", pady=5)

        self.avg_label = ttk.Label(statistics_frame, text="Avg Value: -", anchor="center")
        self.avg_label.grid(column=2, row=1, sticky="nsew", pady=5)

        self.canvas_toggle_button = ttk.Button(statistics_frame, text="Toggle Graph (Hidden)", command=self._toggle_canvas)
        self.canvas_toggle_button.grid(column=1, row=2, sticky="nsew", pady=5)

    def _create_quit_button(self):
        """Creates the button used for safely exiting the app."""
        quit_button = ttk.Button(self.main_frame, text="Exit", style="Accent.TButton", command=self.root.quit)
        quit_button.grid(column=0, row=7, sticky="s", pady=5, columnspan=2)

# ------------------------------------------------------------------
# Event Handlers & Callbacks
# ------------------------------------------------------------------

    def _set_sides_value(self, s: int):
        """Updates the sides value of the dice when the button is clicked.

        Args:
            s (int): The integer value the sides value is set to.
        """
        self.sides_var.set(s)

    def _configure_chart_text(self):
        """Sets readable font sizes for the chart title, labels, and ticks."""
        self.ax.set_title("Distribution of Dice Roll Results", fontsize=11)
        self.ax.set_ylabel("Frequency of Result", fontsize=9)
        self.ax.tick_params(axis="both", labelsize=8)

    def _on_roll(self):
        """Executes the roll calculations and updates the interface.

        Constructs the expression from the user inputs, calculates the results of the dice roll
        and updates the results listbox. Calculates statistics, refreshes the statistical labels and
        renders the updated histogram.
        Displays a warning dialogue if parsing or calculating the results/statistics fails.
        """
        try:
            times_rolled = self.times_rolled_var.get()
            dice_rolled = self.dice_rolled_var.get()
            sides = self.sides_var.get()
            bonus_value = self.bonus_var.get()

            bonus_sign = ""
            if bonus_value >= 0:
                bonus_sign = "+"

            exp = f"{times_rolled}*{dice_rolled}d{sides}{bonus_sign}{bonus_value}"

            results = calculate_roll(exp)

            self.result_listbox.delete(0, tk.END)

            for i, result in enumerate(results):
                if i+1 < 100:
                    self.result_listbox.insert(i+1, f"{i+1}.\t\t{result}")
                else:
                    self.result_listbox.insert(i+1, f"{i+1}.\t{result}")

            stats = calculate_statistics(exp)

            self.min_label.config(text=f"Min Value: {stats.min}")
            self.max_label.config(text=f"Max Value: {stats.max}")
            self.avg_label.config(text=f"Avg Value: {stats.avg}")

            self.ax.clear()
            self.ax.hist(results, bins=range(stats.min, stats.max+2), align='left', rwidth=0.8, color='#4A90E2', edgecolor='black')
            self.ax.set_facecolor("#dcdad6")
            self._configure_chart_text()
            self.ax.set_xticks(range(stats.min, stats.max+1))

            self.canvas.draw()

        except tk.TclError as e:
            messagebox.showwarning("Warning", f"Incorrect use of input field(s): {e}")
        except Exception as e:
            messagebox.showwarning("Warning", str(e))

    def _toggle_canvas(self):
        """Toggles the visibility of the statistical chart."""
        if self.canvas_shown:
            self.canvas_widget.grid_forget()
            self.canvas_toggle_button.config(text="Toggle Graph (Hidden)")
            self.canvas_shown = False
        else:
            self.canvas_widget.grid(column=0, row=0, columnspan=3)
            self.canvas_toggle_button.config(text="Toggle Graph (Shown)")
            self.canvas_shown = True


if __name__ == "__main__":
    root = tk.Tk()
    app = DiceRollerGUI(root)
    root.mainloop()