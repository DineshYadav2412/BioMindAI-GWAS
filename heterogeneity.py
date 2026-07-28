"""
Module: heterogeneity.py

Purpose:
Calculate Cochran's Q statistic for Mendelian Randomization.
"""

import polars as pl
from loguru import logger
from scipy.stats import chi2


def calculate_heterogeneity(
    harmonized: pl.DataFrame,
    ivw_beta: float,
) -> dict:
    """
    Calculate Cochran's Q statistic.

    Parameters
    ----------
    harmonized : pl.DataFrame
    ivw_beta : float

    Returns
    -------
    dict
        Heterogeneity statistics.
    """

    logger.info("Calculating heterogeneity...")

    ratio = (
        harmonized["BETA_outcome"]
        /
        harmonized["BETA"]
    )

    weights = (
        1 /
        (harmonized["SE_outcome"] ** 2)
    )

    q = (
        (
            weights
            *
            (ratio - ivw_beta) ** 2
        ).sum()
    )

    df = harmonized.height - 1

    p = chi2.sf(q, df)

    report = {
        "Q": float(q),
        "df": int(df),
        "p_value": float(p),
        "heterogeneity": (
            "Present"
            if p < 0.05
            else "Not detected"
        ),
    }

    logger.success("Heterogeneity completed.")

    return report