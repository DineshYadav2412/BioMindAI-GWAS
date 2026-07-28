"""
Module: cleaner.py

Purpose:
Clean GWAS summary statistics before downstream analysis.
"""

from pathlib import Path

import polars as pl
from loguru import logger

from config import MIN_P_VALUE, MAX_P_VALUE


def clean_gwas(df: pl.DataFrame) -> tuple[pl.DataFrame, dict]:
    """
    Clean GWAS summary statistics.

    Parameters
    ----------
    df : pl.DataFrame
        Input GWAS dataframe.

    Returns
    -------
    tuple[pl.DataFrame, dict]
        Cleaned dataframe and cleaning report.
    """

    original_rows = df.height
    report: dict[str, int] = {}

    # ---------------------------------------------------------
    # Remove missing SNP IDs
    # ---------------------------------------------------------

    if "SNP" in df.columns:
        before = df.height
        df = df.filter(pl.col("SNP").is_not_null())
        report["missing_snp_removed"] = before - df.height

    # ---------------------------------------------------------
    # Remove missing BETA
    # ---------------------------------------------------------

    if "BETA" in df.columns:
        before = df.height
        df = df.filter(pl.col("BETA").is_not_null())
        report["missing_beta_removed"] = before - df.height

    # ---------------------------------------------------------
    # Remove missing SE
    # ---------------------------------------------------------

    if "SE" in df.columns:
        before = df.height
        df = df.filter(pl.col("SE").is_not_null())
        report["missing_se_removed"] = before - df.height

    # ---------------------------------------------------------
    # Remove missing P-values
    # ---------------------------------------------------------

    if "P" in df.columns:
        before = df.height
        df = df.filter(pl.col("P").is_not_null())
        report["missing_p_removed"] = before - df.height

    # ---------------------------------------------------------
    # Remove invalid P-values
    # ---------------------------------------------------------

    if "P" in df.columns:
        before = df.height

        df = df.filter(
            (pl.col("P") >= MIN_P_VALUE)
            & (pl.col("P") <= MAX_P_VALUE)
        )

        report["invalid_p_removed"] = before - df.height

    # ---------------------------------------------------------
    # Remove duplicate SNPs
    # ---------------------------------------------------------

    if "SNP" in df.columns:
        before = df.height
        df = df.unique(subset="SNP", keep="first")
        report["duplicate_snps_removed"] = before - df.height

    # ---------------------------------------------------------
    # Final statistics
    # ---------------------------------------------------------

    report["original_rows"] = original_rows
    report["final_rows"] = df.height
    report["rows_removed"] = original_rows - df.height

    logger.success(
        "Cleaning completed. "
        f"Removed {report['rows_removed']:,} rows."
    )

    return df, report


def save_cleaned_file(df: pl.DataFrame, output_path: Path) -> None:
    """
    Save the cleaned GWAS dataset.

    Parameters
    ----------
    df : pl.DataFrame
        Cleaned dataframe.
    output_path : Path
        Output CSV file.
    """

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.write_csv(output_path)

    logger.success(f"Saved cleaned file: {output_path}")