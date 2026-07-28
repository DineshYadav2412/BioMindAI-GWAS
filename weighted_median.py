"""
Module: weighted_median.py

Purpose:
Perform Weighted Median Mendelian Randomization.
"""

import numpy as np
import polars as pl
from loguru import logger


def run_weighted_median(
    harmonized: pl.DataFrame,
) -> dict:
    """
    Perform Weighted Median MR.

    Parameters
    ----------
    harmonized : pl.DataFrame

    Returns
    -------
    dict
        Weighted Median result.
    """

    logger.info("Running Weighted Median...")

    required = [
        "BETA",
        "BETA_outcome",
        "SE_outcome",
    ]

    for column in required:
        if column not in harmonized.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    ratio = (
        harmonized["BETA_outcome"]
        /
        harmonized["BETA"]
    ).to_numpy()

    weights = (
        1 /
        (harmonized["SE_outcome"] ** 2)
    ).to_numpy()

    # Sort by ratio estimate
    order = np.argsort(ratio)

    ratio = ratio[order]
    weights = weights[order]

    cumulative_weight = np.cumsum(weights)

    total_weight = cumulative_weight[-1]

    median_index = np.searchsorted(
        cumulative_weight,
        total_weight / 2,
    )

    beta = float(ratio[median_index])

    result = {
        "method": "Weighted Median",
        "nsnp": harmonized.height,
        "beta": beta,
    }

    logger.success("Weighted Median completed.")

    return result