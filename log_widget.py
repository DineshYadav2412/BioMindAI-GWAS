"""
Module: log_widget.py

Purpose:
Display live application logs.
"""

import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText


class LogWidget:
    """Widget for displaying live logs."""

    def __init__(
        self,
        parent,
    ) -> None:

        self.frame = ttk.LabelFrame(
            parent,
            text="Pipeline Log",
            padding=10,
        )

        self.frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10,
        )

        self.create_widgets()

    def create_widgets(self) -> None:
        """Create log display."""

        self.log_text = ScrolledText(
            self.frame,
            wrap="word",
            height=15,
            state="disabled",
            font=("Consolas", 10),
        )

        self.log_text.pack(
            fill="both",
            expand=True,
        )

    def write(
        self,
        message: str,
    ) -> None:
        """Append a log message."""

        self.log_text.configure(state="normal")

        self.log_text.insert(
            tk.END,
            message + "\n",
        )

        self.log_text.see(tk.END)

        self.log_text.configure(state="disabled")

        self.frame.update_idletasks()

    def clear(self) -> None:
        """Clear the log window."""

        self.log_text.configure(state="normal")

        self.log_text.delete(
            "1.0",
            tk.END,
        )

        self.log_text.configure(state="disabled")