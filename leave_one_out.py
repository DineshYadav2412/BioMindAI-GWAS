"""
Module: leave_one_out.py

Purpose:
Perform Leave-One-Out sensitivity analysis for MR.
"""

from loguru import logger
import polars as pl

from tools.mr_ivw import run_ivw


def run_leave_one_out(
    harmonized: pl.DataFrame,
) -> pl.DataFrame:
    """
    Perform Leave-One-Out IVW analysis.

    Parameters
    ----------
    harmonized : pl.DataFrame

    Returns
    -------
    pl.DataFrame
        One IVW result per omitted SNP.
    """

    logger.info("Running Leave-One-Out analysis...")

    if harmonized.height < 3:
        raise ValueError(
            "Leave-One-Out requires at least three SNPs."
        )

    required = {"SNP", "BETA", "BETA_outcome", "SE_outcome"}

    missing = required - set(harmonized.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    results = []

    for i in range(harmonized.height):

        omitted_snp = harmonized[i, "SNP"]

        subset = harmonized.filter(
            pl.arange(0, harmonized.height) != i
        )

        ivw = run_ivw(subset)

        results.append(
            {
                "omitted_snp": omitted_snp,
                "beta": ivw["beta"],
                "se": ivw["se"],
                "z": ivw["z"],
                "p_value": ivw["p_value"],
            }
        )

    logger.success("Leave-One-Out completed.")

    return pl.DataFrame(results)