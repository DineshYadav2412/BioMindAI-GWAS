"""
Module: weighted_mode.py

Purpose:
Perform Weighted Mode Mendelian Randomization.
"""

import numpy as np
import polars as pl
from loguru import logger
from scipy.stats import gaussian_kde


def run_weighted_mode(
    harmonized: pl.DataFrame,
) -> dict:
    """
    Perform Weighted Mode MR.

    Parameters
    ----------
    harmonized : pl.DataFrame

    Returns
    -------
    dict
        Weighted Mode result.
    """

    logger.info("Running Weighted Mode...")

    required = [
        "BETA",
        "BETA_outcome",
        "SE_outcome",
    ]

    missing = [
        col for col in required
        if col not in harmonized.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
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

    # Remove invalid values
    valid = (
        np.isfinite(ratio)
        &
        np.isfinite(weights)
    )

    ratio = ratio[valid]
    weights = weights[valid]

    if len(ratio) < 3:
        raise ValueError(
            "At least three SNPs are required."
        )

    kde = gaussian_kde(
        ratio,
        weights=weights,
    )

    x = np.linspace(
        ratio.min(),
        ratio.max(),
        1000,
    )

    density = kde(x)

    mode_beta = float(
        x[np.argmax(density)]
    )

    result = {
        "method": "Weighted Mode",
        "nsnp": len(ratio),
        "beta": mode_beta,
    }

    logger.success("Weighted Mode completed.")

    return result