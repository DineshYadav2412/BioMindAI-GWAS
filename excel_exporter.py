"""
Module: excel_exporter.py

Purpose:
Export all MR results to a single Excel workbook.
"""

from pathlib import Path

import polars as pl
from loguru import logger
from openpyxl import Workbook


def dataframe_to_sheet(
    workbook: Workbook,
    sheet_name: str,
    dataframe: pl.DataFrame,
) -> None:
    """
    Write a Polars DataFrame to an Excel worksheet.
    """

    worksheet = workbook.create_sheet(title=sheet_name)

    # Header
    worksheet.append(dataframe.columns)

    # Rows
    for row in dataframe.iter_rows():
        worksheet.append(row)


def dictionary_to_sheet(
    workbook: Workbook,
    sheet_name: str,
    dictionary: dict,
) -> None:
    """
    Write a dictionary to an Excel worksheet.
    """

    worksheet = workbook.create_sheet(title=sheet_name)

    worksheet.append(["Parameter", "Value"])

    for key, value in dictionary.items():
        worksheet.append([key, value])


def export_excel(
    output_dir: Path,
    harmonized: pl.DataFrame,
    strong_instruments: pl.DataFrame,
    single_snp: pl.DataFrame,
    leave_one_out: pl.DataFrame,
    ivw: dict,
    egger: dict,
    heterogeneity: dict,
    pleiotropy: dict,
    weighted_median: dict,
    weighted_mode: dict,
) -> Path:
    """
    Export all MR results into one Excel workbook.
    """

    logger.info("Exporting Excel workbook...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    workbook = Workbook()

    # Remove default sheet
    workbook.remove(workbook.active)

    dataframe_to_sheet(
        workbook,
        "Harmonized",
        harmonized,
    )

    dataframe_to_sheet(
        workbook,
        "Strong Instruments",
        strong_instruments,
    )

    dataframe_to_sheet(
        workbook,
        "Single SNP",
        single_snp,
    )

    dataframe_to_sheet(
        workbook,
        "Leave-One-Out",
        leave_one_out,
    )

    dictionary_to_sheet(
        workbook,
        "IVW",
        ivw,
    )

    dictionary_to_sheet(
        workbook,
        "MR-Egger",
        egger,
    )

    dictionary_to_sheet(
        workbook,
        "Heterogeneity",
        heterogeneity,
    )

    dictionary_to_sheet(
        workbook,
        "Pleiotropy",
        pleiotropy,
    )

    dictionary_to_sheet(
        workbook,
        "Weighted Median",
        weighted_median,
    )

    dictionary_to_sheet(
        workbook,
        "Weighted Mode",
        weighted_mode,
    )

    output_file = output_dir / "MR_Results.xlsx"

    workbook.save(output_file)

    logger.success(f"Excel exported: {output_file}")

    return output_file