"""
Module: mr_ivw.py

Purpose:
Perform Inverse Variance Weighted Mendelian Randomization.
"""

import math

import polars as pl
from loguru import logger
from scipy.stats import norm


def run_ivw(
    harmonized: pl.DataFrame,
) -> dict:
    """
    Perform IVW Mendelian Randomization.

    Parameters
    ----------
    harmonized : pl.DataFrame

    Returns
    -------
    dict
        IVW results.
    """

    logger.info("Running IVW MR...")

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
        harmonized["BETA_outcome"] /
        harmonized["BETA"]
    )

    weights = 1 / (
        harmonized["SE_outcome"] ** 2
    )

    beta = (
        (ratio * weights).sum()
    ) / weights.sum()

    se = math.sqrt(
        1 / weights.sum()
    )

    z = beta / se

    p = 2 * (
        1 - norm.cdf(abs(z))
    )

    result = {
        "method": "Inverse Variance Weighted",
        "nsnp": harmonized.height,
        "beta": float(beta),
        "se": float(se),
        "z": float(z),
        "p_value": float(p),
    }

    logger.success("IVW completed.")

    return result