"""
Module: report_generator.py

Purpose:
Generate reports for the BioMind AI preprocessing pipeline.
"""

from pathlib import Path
import json

from loguru import logger


def save_json_report(report: dict, output_file: Path) -> None:
    """
    Save a dictionary as a JSON report.

    Parameters
    ----------
    report : dict
        Report dictionary.
    output_file : Path
        Output JSON file.
    """

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    logger.success(f"Saved report: {output_file}")


def save_summary(
    qc_report: dict,
    validation_report: dict,
    cleaning_report: dict,
    output_file: Path,
) -> None:
    """
    Save a human-readable pipeline summary.
    """

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write("BioMind AI Pipeline Summary\n")
        file.write("=" * 60 + "\n\n")

        file.write("QC REPORT\n")
        file.write("-" * 40 + "\n")

        for key, value in qc_report.items():
            file.write(f"{key}: {value}\n")

        file.write("\nVALIDATION REPORT\n")
        file.write("-" * 40 + "\n")

        for key, value in validation_report.items():
            file.write(f"{key}: {value}\n")

        file.write("\nCLEANING REPORT\n")
        file.write("-" * 40 + "\n")

        for key, value in cleaning_report.items():
            file.write(f"{key}: {value}\n")

    logger.success(f"Saved summary: {output_file}")