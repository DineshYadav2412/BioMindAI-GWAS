"""
Module: f_statistics.py

Purpose:
Calculate instrument strength using the F-statistic.
"""

import polars as pl
from loguru import logger


F_THRESHOLD = 10.0


def calculate_f_statistics(
    df: pl.DataFrame,
) -> tuple[pl.DataFrame, dict]:
    """
    Calculate F-statistics for each SNP.

    Parameters
    ----------
    df : pl.DataFrame

    Returns
    -------
    tuple
        Updated dataframe and report.
    """

    logger.info("Calculating F statistics...")

    df = df.with_columns(
        (
            (pl.col("BETA") ** 2) /
            (pl.col("SE") ** 2)
        ).alias("F_STAT")
    )

    strong = df.filter(
        pl.col("F_STAT") >= F_THRESHOLD
    )

    report = {
        "total_snps": df.height,
        "strong_instruments": strong.height,
        "weak_instruments": df.height - strong.height,
        "threshold": F_THRESHOLD,
    }

    logger.success(
        f"{strong.height:,} strong instruments retained."
    )

    return strong, report