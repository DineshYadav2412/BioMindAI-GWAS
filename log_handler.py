"""
Custom Loguru sink for the GUI.
"""

from gui.log_widget import LogWidget


class GuiLogHandler:
    """Forward Loguru messages to the GUI."""

    def __init__(
        self,
        widget: LogWidget,
    ) -> None:
        self.widget = widget

    def write(
        self,
        message,
    ) -> None:
        text = str(message).strip()

        if text:
            self.widget.write(text)