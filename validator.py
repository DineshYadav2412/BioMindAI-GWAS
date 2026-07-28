"""
Module: validator.py

Purpose:
Perform advanced biological validation of GWAS summary statistics.
"""

import polars as pl
from loguru import logger

from config import (
    MIN_P_VALUE,
    MAX_P_VALUE,
    MIN_CHROMOSOME,
    MAX_CHROMOSOME,
)

# ============================================================
# Required columns
# ============================================================

REQUIRED_COLUMNS = [
    "SNP",
    "CHR",
    "POS",
    "BETA",
    "SE",
    "P",
]


def validate_gwas(df: pl.DataFrame) -> dict:
    """
    Perform biological validation of GWAS summary statistics.

    Parameters
    ----------
    df : pl.DataFrame
        GWAS summary statistics.

    Returns
    -------
    dict
        Validation report.
    """

    report: dict = {}

    # =========================================================
    # Required columns
    # =========================================================

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    report["missing_columns"] = missing_columns

    # =========================================================
    # Duplicate SNP IDs
    # =========================================================

    if "SNP" in df.columns:

        duplicate_snps = (
            df.group_by("SNP")
            .len()
            .filter(pl.col("len") > 1)
            .height
        )

    else:
        duplicate_snps = None

    report["duplicate_snps"] = duplicate_snps

    # =========================================================
    # Missing values
    # =========================================================

    missing_values = {}

    for column in REQUIRED_COLUMNS:
        if column in df.columns:
            missing_values[column] = df[column].null_count()

    report["missing_values"] = missing_values

    # =========================================================
    # Invalid P-values
    # =========================================================

    if "P" in df.columns:

        invalid_p = (
            df.filter(
                (pl.col("P") < MIN_P_VALUE)
                | (pl.col("P") > MAX_P_VALUE)
            )
            .height
        )

    else:
        invalid_p = None

    report["invalid_p_values"] = invalid_p

    # =========================================================
    # Invalid Standard Errors
    # =========================================================

    if "SE" in df.columns:

        invalid_se = (
            df.filter(pl.col("SE") <= 0)
            .height
        )

    else:
        invalid_se = None

    report["invalid_se"] = invalid_se

    # =========================================================
    # Invalid Beta
    # =========================================================

    if "BETA" in df.columns:

        invalid_beta = (
            df.filter(pl.col("BETA").is_nan())
            .height
        )

    else:
        invalid_beta = None

    report["invalid_beta"] = invalid_beta

    # =========================================================
    # Invalid Chromosomes
    # =========================================================

    if "CHR" in df.columns:

        invalid_chr = (
            df.filter(
                (pl.col("CHR") < MIN_CHROMOSOME)
                | (pl.col("CHR") > MAX_CHROMOSOME)
            )
            .height
        )

    else:
        invalid_chr = None

    report["invalid_chromosomes"] = invalid_chr

    # =========================================================
    # Invalid Positions
    # =========================================================

    if "POS" in df.columns:

        invalid_pos = (
            df.filter(pl.col("POS") <= 0)
            .height
        )

    else:
        invalid_pos = None

    report["invalid_positions"] = invalid_pos

    logger.success("Validation completed successfully.")

    return report