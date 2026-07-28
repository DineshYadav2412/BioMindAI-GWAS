"""
Main GUI application for BioMind AI.
"""

import tkinter as tk

from gui.main_window import MainWindow


def main() -> None:
    """Start BioMind AI."""

    root = tk.Tk()

    MainWindow(root)

    root.mainloop()


if __name__ == "__main__":
    main()