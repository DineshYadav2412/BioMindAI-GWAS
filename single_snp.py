"""
Module: single_snp.py

Purpose:
Perform Single SNP Mendelian Randomization analysis.
"""

import numpy as np
import polars as pl
from loguru import logger
from scipy.stats import norm


def run_single_snp(
    harmonized: pl.DataFrame,
) -> pl.DataFrame:
    """
    Perform Single SNP MR analysis.

    Parameters
    ----------
    harmonized : pl.DataFrame

    Returns
    -------
    pl.DataFrame
        Single SNP MR results.
    """

    logger.info("Running Single SNP analysis...")

    required = [
        "SNP",
        "BETA",
        "SE",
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

    beta_exp = harmonized["BETA"].to_numpy()
    beta_out = harmonized["BETA_outcome"].to_numpy()
    se_out = harmonized["SE_outcome"].to_numpy()

    estimate = beta_out / beta_exp

    se = se_out / np.abs(beta_exp)

    z = estimate / se

    p = 2 * norm.sf(np.abs(z))

    lower = estimate - 1.96 * se
    upper = estimate + 1.96 * se

    result = pl.DataFrame(
        {
            "SNP": harmonized["SNP"],
            "Estimate": estimate,
            "SE": se,
            "Lower95CI": lower,
            "Upper95CI": upper,
            "Z": z,
            "P": p,
        }
    )

    logger.success("Single SNP analysis completed.")

    return result