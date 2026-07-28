"""
Module: harmonizer.py

Purpose:
Harmonize exposure and outcome GWAS summary statistics.
"""

from pathlib import Path

import polars as pl
from loguru import logger


def load_dataset(file_path: Path) -> pl.DataFrame:
    """
    Load a cleaned GWAS dataset.
    """

    logger.info(f"Loading dataset: {file_path}")

    return pl.read_csv(file_path)


def harmonize(
    exposure: pl.DataFrame,
    outcome: pl.DataFrame,
) -> tuple[pl.DataFrame, dict]:
    """
    Harmonize exposure and outcome datasets.

    Parameters
    ----------
    exposure : pl.DataFrame
    outcome : pl.DataFrame

    Returns
    -------
    tuple
        Harmonized dataframe and harmonization report.
    """

    logger.info("Matching SNPs...")

    merged = exposure.join(
        outcome,
        on="SNP",
        how="inner",
        suffix="_outcome",
    )

    report = {}

    report["matched_snps"] = merged.height

    # --------------------------------------------------------
    # Allele alignment
    # --------------------------------------------------------

    aligned = (
        (merged["EA"] == merged["EA_outcome"])
        &
        (merged["OA"] == merged["OA_outcome"])
    )

    reversed_alignment = (
        (merged["EA"] == merged["OA_outcome"])
        &
        (merged["OA"] == merged["EA_outcome"])
    )

    report["aligned_snps"] = int(aligned.sum())
    report["reversed_snps"] = int(reversed_alignment.sum())

    # --------------------------------------------------------
    # Flip outcome beta
    # --------------------------------------------------------

    merged = merged.with_columns(
        pl.when(
            (pl.col("EA") == pl.col("OA_outcome"))
            &
            (pl.col("OA") == pl.col("EA_outcome"))
        )
        .then(-pl.col("BETA_outcome"))
        .otherwise(pl.col("BETA_outcome"))
        .alias("BETA_outcome")
    )

    harmonized = merged.filter(
        aligned | reversed_alignment
    )

    report["harmonized_snps"] = harmonized.height
    report["removed_snps"] = (
        merged.height - harmonized.height
    )

    logger.success(
        f"Harmonized {harmonized.height:,} SNPs."
    )

    return harmonized, report


def save_harmonized(
    df: pl.DataFrame,
    output_path: Path,
) -> None:
    """
    Save harmonized dataset.
    """

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.write_csv(output_path)

    logger.success(
        f"Saved harmonized dataset: {output_path}"
    )