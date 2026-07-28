"""
Module: instrument_selector.py

Purpose:
Select genome-wide significant SNPs for MR.
"""

import polars as pl
from loguru import logger

from config import GENOME_WIDE_SIGNIFICANCE


def select_instruments(
    df: pl.DataFrame,
) -> tuple[pl.DataFrame, dict]:
    """
    Select genome-wide significant instruments.

    Parameters
    ----------
    df : pl.DataFrame

    Returns
    -------
    tuple
        Instrument dataframe and report.
    """

    logger.info("Selecting instruments...")

    report = {}

    report["total_snps"] = df.height

    instruments = df.filter(
        pl.col("P") < GENOME_WIDE_SIGNIFICANCE
    )

    report["selected_snps"] = instruments.height

    report["removed_snps"] = (
        report["total_snps"] -
        report["selected_snps"]
    )

    logger.success(
        f"{instruments.height:,} instruments selected."
    )

    return instruments, report