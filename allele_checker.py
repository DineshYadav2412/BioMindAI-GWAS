"""
Module: allele_checker.py

Purpose:
Validate effect and other alleles in GWAS summary statistics.
"""

from loguru import logger
import polars as pl

from config import VALID_ALLELES


PALINDROMIC_PAIRS = {
    ("A", "T"),
    ("T", "A"),
    ("C", "G"),
    ("G", "C"),
}


def check_alleles(df: pl.DataFrame) -> dict:
    """
    Validate alleles in a GWAS dataset.

    Parameters
    ----------
    df : pl.DataFrame

    Returns
    -------
    dict
        Allele validation report.
    """

    report = {}

    if "EA" not in df.columns or "OA" not in df.columns:

        logger.warning("EA/OA columns not found.")

        report["missing_columns"] = True

        return report

    report["missing_columns"] = False

    # -------------------------------------------------------
    # Convert to uppercase
    # -------------------------------------------------------

    df = df.with_columns(
        [
            pl.col("EA").str.to_uppercase(),
            pl.col("OA").str.to_uppercase(),
        ]
    )

    # -------------------------------------------------------
    # Invalid Effect Alleles
    # -------------------------------------------------------

    invalid_ea = (
        df.filter(
            ~pl.col("EA").is_in(list(VALID_ALLELES))
        ).height
    )

    report["invalid_effect_alleles"] = invalid_ea

    # -------------------------------------------------------
    # Invalid Other Alleles
    # -------------------------------------------------------

    invalid_oa = (
        df.filter(
            ~pl.col("OA").is_in(list(VALID_ALLELES))
        ).height
    )

    report["invalid_other_alleles"] = invalid_oa

    # -------------------------------------------------------
    # EA == OA
    # -------------------------------------------------------

    identical = (
        df.filter(
            pl.col("EA") == pl.col("OA")
        ).height
    )

    report["identical_alleles"] = identical

    # -------------------------------------------------------
    # Palindromic SNPs
    # -------------------------------------------------------

    palindromic = (
        df.filter(
            pl.struct(["EA", "OA"]).map_elements(
                lambda row: (row["EA"], row["OA"]) in PALINDROMIC_PAIRS,
                return_dtype=pl.Boolean,
            )
        ).height
    )

    report["palindromic_snps"] = palindromic

    logger.success("Allele validation completed.")

    return report