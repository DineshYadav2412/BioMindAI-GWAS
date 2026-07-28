"""
Module: progress_widget.py

Purpose:
Display pipeline progress.
"""

import tkinter as tk
from tkinter import ttk


class ProgressWidget:
    """Pipeline progress widget."""

    def __init__(
        self,
        parent,
    ) -> None:

        self.frame = ttk.LabelFrame(
            parent,
            text="Pipeline Progress",
            padding=10,
        )

        self.frame.pack(
            fill="x",
            padx=15,
            pady=10,
        )

        self.status = tk.StringVar(
            value="Ready"
        )

        self.progress = tk.DoubleVar(
            value=0
        )

        self.create_widgets()

    def create_widgets(self) -> None:

        self.status_label = ttk.Label(
            self.frame,
            textvariable=self.status,
            font=("Segoe UI", 10),
        )

        self.status_label.pack(
            anchor="w",
            pady=(0, 8),
        )

        self.progressbar = ttk.Progressbar(
            self.frame,
            orient="horizontal",
            mode="determinate",
            maximum=100,
            variable=self.progress,
        )

        self.progressbar.pack(
            fill="x",
        )

    def update_progress(
        self,
        value: float,
        message: str,
    ) -> None:
        """Update progress."""

        self.progress.set(value)

        self.status.set(message)

        self.frame.update_idletasks()

    def reset(self) -> None:
        """Reset progress."""

        self.progress.set(0)

        self.status.set("Ready")