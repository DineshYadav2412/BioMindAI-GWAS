"""
Module: toolbar.py

Purpose:
Create the application toolbar.
"""

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


class ToolBar:
    """Toolbar for BioMind AI."""

    def __init__(
        self,
        parent,
    ) -> None:

        self.frame = ttk.Frame(
            parent,
            padding=(5, 5),
        )

        self.frame.pack(
            fill="x",
        )

        self.create_buttons()

    def create_buttons(self) -> None:
        """Create toolbar buttons."""

        ttk.Button(
            self.frame,
            text="📂 Exposure",
            command=self.open_exposure,
        ).pack(
            side="left",
            padx=5,
        )

        ttk.Button(
            self.frame,
            text="📂 Outcome",
            command=self.open_outcome,
        ).pack(
            side="left",
            padx=5,
        )

        ttk.Separator(
            self.frame,
            orient="vertical",
        ).pack(
            side="left",
            fill="y",
            padx=10,
        )

        ttk.Button(
            self.frame,
            text="▶ Run",
            command=self.run_analysis,
        ).pack(
            side="left",
            padx=5,
        )

        ttk.Button(
            self.frame,
            text="📊 Results",
            command=self.show_results,
        ).pack(
            side="left",
            padx=5,
        )

        ttk.Button(
            self.frame,
            text="📑 Report",
            command=self.generate_report,
        ).pack(
            side="left",
            padx=5,
        )

        ttk.Button(
            self.frame,
            text="⚙ Settings",
            command=self.open_settings,
        ).pack(
            side="right",
            padx=5,
        )

    # ----------------------------------------------------
    # Button Callbacks
    # ----------------------------------------------------

    def open_exposure(self):

        messagebox.showinfo(
            "Exposure",
            "Exposure file selection will be implemented next.",
        )

    def open_outcome(self):

        messagebox.showinfo(
            "Outcome",
            "Outcome file selection will be implemented next.",
        )

    def run_analysis(self):

        messagebox.showinfo(
            "Run",
            "Pipeline execution will be implemented next.",
        )

    def show_results(self):

        messagebox.showinfo(
            "Results",
            "Results dashboard coming soon.",
        )

    def generate_report(self):

        messagebox.showinfo(
            "Report",
            "Report generation coming soon.",
        )

    def open_settings(self):

        messagebox.showinfo(
            "Settings",
            "Settings dialog coming soon.",
        )