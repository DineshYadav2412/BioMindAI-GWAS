"""
Main application window.
"""

import tkinter as tk
from tkinter import ttk

from gui.menu_bar import MenuBar
from gui.toolbar import ToolBar
from gui.file_selector import FileSelector
from tools.gui.progress_widget import ProgressWidget
from gui.progress_widget import ProgressWidget
from gui.log_widget import LogWidget









class MainWindow:
    """Main BioMind AI window."""

    def __init__(
        self,
        root: tk.Tk,
    ) -> None:
        self.root = root

        self.root.title("BioMind AI")

        self.root.geometry("1200x800")

        self.root.minsize(
            1000,
            700,
        )

        # -----------------------------------------------------
        # Create Menu Bar
        # -----------------------------------------------------
        MenuBar(self.root)

        # -----------------------------------------------------
        # Create Main Widgets
        # -----------------------------------------------------
        self.create_widgets()

    def create_widgets(self) -> None:
        """Create the main window widgets."""

        # -----------------------------------------------------
        # Main Frame
        # -----------------------------------------------------

        main_frame = ttk.Frame(
            self.root,
            padding=20,
        )

        main_frame.pack(
            fill="both",
            expand=True,
        )

        # -----------------------------------------------------
        # Title
        # -----------------------------------------------------

        title = ttk.Label(
            main_frame,
            text="BioMind AI",
            font=("Segoe UI", 24, "bold"),
        )

        title.pack(
            pady=(10, 5),
        )

        # -----------------------------------------------------
        # Subtitle
        # -----------------------------------------------------

        subtitle = ttk.Label(
            main_frame,
            text="GWAS & Mendelian Randomization Platform",
            font=("Segoe UI", 12),
        )

        subtitle.pack(
            pady=(0, 20),
        )

        # -----------------------------------------------------
        # Separator
        # -----------------------------------------------------

        ttk.Separator(
            main_frame,
            orient="horizontal",
        ).pack(
            fill="x",
            pady=(0, 20),
        )
        
        # -----------------------------------------------------
        # Toolbar
        # -----------------------------------------------------

        ToolBar(main_frame)
        
        
        # -----------------------------------------------------
        # File Selector
        # -----------------------------------------------------

        self.file_selector = FileSelector(
        main_frame,
        )
        
        # -----------------------------------------------------
        # Progress Widget
        # -----------------------------------------------------

        self.progress_widget = ProgressWidget(
        main_frame,
        )
        
        # -----------------------------------------------------
        # Log Widget
        # -----------------------------------------------------

        self.log_widget = LogWidget(
        main_frame,
        )
        
        
        
        
        
        
        
        
        

        # -----------------------------------------------------
        # Welcome Message
        # -----------------------------------------------------

        welcome = ttk.Label(
            main_frame,
            text=(
                "Welcome to BioMind AI.\n\n"
                "Select your GWAS datasets and run a complete "
                "Mendelian Randomization analysis.\n\n"
                "Use the File menu to begin."
            ),
            justify="center",
            font=("Segoe UI", 11),
        )

        welcome.pack(
            pady=20,
        )