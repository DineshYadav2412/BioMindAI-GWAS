"""
Module: file_selector.py

Purpose:
Exposure and Outcome file selector.
"""

from pathlib import Path
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog


class FileSelector:
    """Widget for selecting GWAS files."""

    def __init__(
        self,
        parent,
    ) -> None:

        self.exposure_path: Path | None = None
        self.outcome_path: Path | None = None

        self.frame = ttk.LabelFrame(
            parent,
            text="GWAS Files",
            padding=10,
        )

        self.frame.pack(
            fill="x",
            padx=15,
            pady=10,
        )

        self.create_widgets()

    def create_widgets(self) -> None:
        """Create file selection widgets."""

        # Exposure
        ttk.Label(
            self.frame,
            text="Exposure:",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=5,
            pady=5,
        )

        self.exposure_label = ttk.Label(
            self.frame,
            text="No file selected",
            width=70,
        )

        self.exposure_label.grid(
            row=0,
            column=1,
            sticky="w",
            padx=5,
        )

        ttk.Button(
            self.frame,
            text="Browse",
            command=self.select_exposure,
        ).grid(
            row=0,
            column=2,
            padx=5,
        )

        # Outcome
        ttk.Label(
            self.frame,
            text="Outcome:",
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=5,
            pady=5,
        )

        self.outcome_label = ttk.Label(
            self.frame,
            text="No file selected",
            width=70,
        )

        self.outcome_label.grid(
            row=1,
            column=1,
            sticky="w",
            padx=5,
        )

        ttk.Button(
            self.frame,
            text="Browse",
            command=self.select_outcome,
        ).grid(
            row=1,
            column=2,
            padx=5,
        )

    def select_exposure(self) -> None:
        """Select exposure GWAS."""

        filename = filedialog.askopenfilename(
            title="Select Exposure GWAS",
            filetypes=[
                ("CSV", "*.csv"),
                ("TSV", "*.tsv"),
                ("TXT", "*.txt"),
                ("All Files", "*.*"),
            ],
        )

        if filename:
            self.exposure_path = Path(filename)
            self.exposure_label.config(
                text=self.exposure_path.name
            )

    def select_outcome(self) -> None:
        """Select outcome GWAS."""

        filename = filedialog.askopenfilename(
            title="Select Outcome GWAS",
            filetypes=[
                ("CSV", "*.csv"),
                ("TSV", "*.tsv"),
                ("TXT", "*.txt"),
                ("All Files", "*.*"),
            ],
        )

        if filename:
            self.outcome_path = Path(filename)
            self.outcome_label.config(
                text=self.outcome_path.name
            )

    def get_files(self) -> tuple[Path | None, Path | None]:
        """Return selected files."""

        return (
            self.exposure_path,
            self.outcome_path,
        )