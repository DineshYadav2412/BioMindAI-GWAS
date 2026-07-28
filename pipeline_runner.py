"""
Module: pipeline_runner.py

Purpose:
Run the MR pipeline in a background thread.
"""

from __future__ import annotations

import threading
from pathlib import Path
from typing import Callable

from loguru import logger

from mr_pipeline import run_pipeline


class PipelineRunner:
    """Execute the MR pipeline."""

    def __init__(
        self,
        progress_widget,
        log_widget,
    ) -> None:

        self.progress_widget = progress_widget
        self.log_widget = log_widget

    def start(
        self,
        exposure: Path,
        outcome: Path,
    ) -> None:
        """Start pipeline thread."""

        thread = threading.Thread(
            target=self.run,
            args=(exposure, outcome),
            daemon=True,
        )

        thread.start()

    def run(
        self,
        exposure: Path,
        outcome: Path,
    ) -> None:
        """Execute the pipeline."""

        try:

            self.progress_widget.reset()

            self.progress_widget.update_progress(
                5,
                "Starting pipeline...",
            )

            logger.info("Pipeline started")

            results = run_pipeline(
                exposure_file=exposure,
                outcome_file=outcome,
                progress_callback=self.update_progress,
            )

            self.progress_widget.update_progress(
                100,
                "Analysis completed successfully.",
            )

            logger.success("Pipeline finished")

            return results

        except Exception as error:

            logger.exception(error)

            self.progress_widget.update_progress(
                0,
                "Analysis failed.",
            )