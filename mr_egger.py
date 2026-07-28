"""
Module: mr_egger.py

Purpose:
Perform MR-Egger regression.
"""

import numpy as np
import polars as pl
from loguru import logger
from scipy import stats


def run_mr_egger(
    harmonized: pl.DataFrame,
) -> dict:
    """
    Perform MR-Egger regression.

    Parameters
    ----------
    harmonized : pl.DataFrame

    Returns
    -------
    dict
        MR-Egger results.
    """

    logger.info("Running MR-Egger...")

    required = [
        "BETA",
        "BETA_outcome",
    ]

    for column in required:
        if column not in harmonized.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    x = harmonized["BETA"].to_numpy()

    y = harmonized["BETA_outcome"].to_numpy()

    slope, intercept, r_value, p_value, std_err = stats.linregress(
        x,
        y,
    )

    result = {
        "method": "MR Egger",
        "nsnp": harmonized.height,
        "beta": float(slope),
        "intercept": float(intercept),
        "se": float(std_err),
        "p_value": float(p_value),
        "r_squared": float(r_value ** 2),
    }

    logger.success("MR-Egger completed.")

    return result