"""
Module: menu_bar.py

Purpose:
Create the application menu bar.
"""

import tkinter as tk
from tkinter import messagebox



class MenuBar:
    """Application menu bar."""

    def __init__(
        self,
        root: tk.Tk,
    ) -> None:

        self.root = root

        self.menu = tk.Menu(root)

        self.create_file_menu()
        self.create_help_menu()

        root.config(menu=self.menu)

    # ---------------------------------------------------------
    # File Menu
    # ---------------------------------------------------------

    def create_file_menu(self) -> None:

        file_menu = tk.Menu(
            self.menu,
            tearoff=False,
        )

        file_menu.add_command(
            label="New Analysis",
            command=self.new_analysis,
        )

        file_menu.add_separator()

        file_menu.add_command(
            label="Exit",
            command=self.root.quit,
        )

        self.menu.add_cascade(
            label="File",
            menu=file_menu,
        )

    # ---------------------------------------------------------
    # Help Menu
    # ---------------------------------------------------------

    def create_help_menu(self) -> None:

        help_menu = tk.Menu(
            self.menu,
            tearoff=False,
        )

        help_menu.add_command(
            label="About",
            command=self.show_about,
        )

        self.menu.add_cascade(
            label="Help",
            menu=help_menu,
        )

    # ---------------------------------------------------------
    # Menu Commands
    # ---------------------------------------------------------

    def new_analysis(self) -> None:

        messagebox.showinfo(
            "BioMind AI",
            "Ready for a new analysis.",
        )

    def show_about(self) -> None:

        messagebox.showinfo(
            "About BioMind AI",
            (
                "BioMind AI\n\n"
                "Version 1.0\n\n"
                "A desktop platform for GWAS and "
                "Mendelian Randomization analysis."
            ),
        )